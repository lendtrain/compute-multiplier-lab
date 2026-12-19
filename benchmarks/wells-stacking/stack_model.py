"""Depth-parameterized version of the audited causal Transformer, with untied copy-and-expand."""
import math
import numpy as np
from corpus import S,B,D,V
W=96
Q=.5
CAUSAL=np.triu(np.ones((S,S),bool),1)
def params(depth):return int(V*D+S*D+D*V+depth*(4*D**2+2*D*W))
def dense_per_target(depth):return int(2*(depth*(4*D*D+2*D*W+2*S*D)+D*V))
def fwd_charge(depth):return dense_per_target(depth)+8*(depth*(6*D+3*W+2*S)+2*V)
def train_dense(depth):return 3*B*S*dense_per_target(depth)
def train_reserve(depth):
    return 48*params(depth)+12*B*S*(depth*(8*D+3*W+2*S)+2*V)
def unit(depth):return train_dense(depth)+train_reserve(depth)
RESET_AND_COPY=4*params(4)
def initial(seed,dtype=np.float32):
    rg=np.random.default_rng(seed)
    def ga(shape,scale):return (rg.standard_normal(shape)*scale).astype(dtype)
    return [ga((V,D),.25),ga((S,D),.05),ga((4,D,3*D),D**-.5),ga((4,D,D),D**-.5),
            ga((4,D,W),D**-.5),ga((4,W,D),W**-.5),ga((D,V),D**-.5)]
def norm(x):
    i=(np.mean(x*x,axis=-1,keepdims=True)+1.e-5)**-.5
    return x*i,i
def dn(d,r,i):return i*(d-r*np.mean(r*d,axis=-1,keepdims=True))
def mm(a,b):return a.reshape(-1,a.shape[-1]).T@b.reshape(-1,b.shape[-1])
def forward(p,batch,grad=None,logits=False):
    tok=batch[:,:S];y=batch[:,1:S+1];n=len(batch)*S
    x=p[0][tok]+p[1];states=[];f=Q
    for j in range(p[2].shape[0]):
        r,i=norm(x);q,k,v=np.split(r@p[2][j],3,-1)
        s=q@k.swapaxes(1,2)*D**-.5;s[:,CAUSAL]=-np.inf
        h=np.exp(s-s.max(-1,keepdims=True));h/=h.sum(-1,keepdims=True)
        hv=h@v;u=x+f*(hv@p[3][j]);rr,ii=norm(u);g=np.tanh(rr@p[4][j]);x=u+f*(g@p[5][j])
        if grad is not None:states.append((j,r,i,q,k,v,h,hv,rr,ii,g))
    rr,ii=norm(x);s=rr@p[6]
    if logits:return s
    z=s.reshape(n,V); z-=z.max(1,keepdims=True)
    s=np.exp(z);s/=s.sum(-1,keepdims=True);ix=np.arange(n)
    loss=-float(np.log(s[ix,y.ravel()].clip(1e-30)).mean(dtype="d"))
    if grad is not None:
        s[ix,y.ravel()]-=1.;dz=s.reshape(*y.shape,V)/n
        grad[6]+=mm(rr,dz);dx=dn(dz@p[6].T,rr,ii)
        for j,r,i,q,k,v,h,hv,rr,ii,g in reversed(states):
            grad[5][j]+=f*mm(g,dx);dg=(f*dx@p[5][j].T)*(1-g*g);grad[4][j]+=mm(rr,dg);du=dx+dn(dg@p[4][j].T,rr,ii)
            grad[3][j]+=f*mm(hv,du);dhv=f*du@p[3][j].T;dh=dhv@v.swapaxes(1,2);dv=h.swapaxes(1,2)@dhv
            ds=h*(dh-(dh*h).sum(-1,keepdims=True));dq=ds@k*D**-.5;dk=ds.swapaxes(1,2)@q*D**-.5
            cat=np.concatenate((dq,dk,dv),axis=-1);grad[2][j]+=mm(r,cat);dx=du+dn(cat@p[2][j].T,r,i)
        grad[1]+=dx.sum(axis=0);np.add.at(grad[0],tok.ravel(),dx.reshape(-1,D))
    return loss

class Opt:
    def __init__(self,seed,depth,dtype=np.float32):
        parent=initial(seed,dtype)
        self.p=[a[:depth].copy() if 2<=j<=5 else a.copy() for j,a in enumerate(parent)]
        self.spare_blocks=[parent[j][2:].copy() for j in range(2,6)]
        self.depth=depth;self.training_step=0;self.optimizer_reset_count=0
        self.init_slots()
    def init_slots(self):
        self.m=[np.zeros_like(a) for a in self.p];self.v=[np.zeros_like(a) for a in self.p]
        self.g=[np.zeros_like(a) for a in self.p];self.age=0
    def grow(self,random=False):
        assert self.depth==2
        for j in range(2,6):
            a=self.p[j];self.p[j]=np.concatenate((a,self.spare_blocks[j-2] if random else a),axis=0)
        self.depth=4;self.init_slots();self.optimizer_reset_count+=1
    def train(self,b,lr):
        for g in self.g:g.fill(0)
        f=forward(self.p,b,self.g);assert math.isfinite(f)
        clip=max(1.,math.sqrt(sum(float(np.sum(g*g,dtype="d")) for g in self.g)))
        self.age+=1;self.training_step+=1
        for p,m,v,g in zip(self.p,self.m,self.v,self.g):
            g/=clip;m*=.9;m+=.1*g;v*=.95;v+=.05*g**2
            p-=lr*(m/(1-.9**self.age)/(np.sqrt(v/(1-.95**self.age))+1e-8)+.1*p)
        return f,clip
def checks():
    rg=np.random.default_rng(223001)
    b=rg.integers(0,V,(B,S+2));errs={}
    for n in (2,4):
        a=Opt(104390,n,np.float64)
        base=forward(a.p,b,logits=True);fut=0.
        for i in range(S):
            v=b.copy();v[:,i+1:]=rg.integers(0,V,v[:,i+1:].shape)
            fut=max(fut,float(np.max(np.abs(base[:,:i+1]-forward(a.p,v,logits=True)[:,:i+1]))))
        assert fut==0.0
        for kind,js in [("all",list(range(7))),("blocks",[2,3,4,5]),("output",[0,1,6])]:
            dr=[rg.normal(size=w.shape)/np.sqrt(w.size) if j in js else np.zeros_like(w) for j,w in enumerate(a.p)]
            for v in a.g:v.fill(0.)
            forward(a.p,b,a.g);exact=sum(float(np.sum(x*y)) for x,y in zip(dr,a.g))
            eps=1.e-5
            plus=forward([w+eps*x for w,x in zip(a.p,dr)],b);minus=forward([w-eps*x for w,x in zip(a.p,dr)],b)
            err=abs((plus-minus)/(2*eps)-exact);assert err<2e-8;errs[f"depth{n}/{kind}"]=err
    before=[]
    for random in (False,True):
        a=Opt(124390,2,np.float64)
        for _ in range(3):a.train(b,.009)
        x=[w.copy() for w in a.p];old=forward(a.p,b,logits=True);assert a.age==3
        a.grow(random)
        d=Opt(124390,4,np.float64)
        for j in range(7):
            if 2<=j<=5:
                np.testing.assert_array_equal(a.p[j][:2],x[j]);np.testing.assert_array_equal(a.p[j][2:],d.p[j][2:] if random else x[j])
                assert not np.shares_memory(a.p[j][:2],a.p[j][2:])
            else:np.testing.assert_array_equal(a.p[j],x[j])
        assert a.age==0 and a.training_step==3 and a.depth==4 and sum(p.size for p in a.p)==params(4)
        assert all(not np.any(x) for x in a.v+a.m)
        jump=float(np.max(np.abs(old-forward(a.p,b,logits=True))))
        assert jump>1.e-7 # direct stacking deliberately is not function-preserving
        a.train(b,.002);assert a.age==1 and a.training_step==4
        before.append(dict(random=random,logit_jump=jump,final_params=params(4)))
    return {"causality_checks":2*S,"numerical_gradient_abs_errors":errs,"growth_checks":before,
        "matrix_flops_per_training_update":{i:train_dense(i) for i in (2,4)},
        "overhead_reserve_per_training_update":{i:train_reserve(i) for i in (2,4)}}

