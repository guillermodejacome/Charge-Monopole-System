"""Simulation A: charge-monopole motion. Run: python simulation_A.py
Dependencies: numpy, scipy, matplotlib. Outputs PNG and CSV in simulation_A_results.
"""

"""Libraries"""
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from pathlib import Path



N=85 #last two digits of student ID
K=0.5+N/100 #coupling constant
TH=np.deg2rad(30+N/2) #initial angle
R0=np.array([0.,0.,1.]) #initial position vector
V0=np.array([np.sin(TH),0.,np.cos(TH)]) #initial velocity vector
T=np.linspace(-5,5,2001) #discrete time steps to evaluate the numerical solution. backward and forward 
TOLS=10.**(-np.arange(3,13)) #array of integrator tolerances 



OUT=Path(__file__).resolve().parent/'simulation_A_results' #directory to organize the resulting files
OUT.mkdir(exist_ok=True) #creation of the directory



def rhs(t,y,k): #the definition of our 6 main differential equations. solve_ivp is designed to solve dy/dt = f(t,y), rhs is precisely f. The argument t: instant time of evaluation; y: vector that has the info of the instantaneous state of the particle, k: coupling constant
    r,v=y[:3],y[3:] #slicing, separates position and velocity   
    return np.r_[v,k*np.cross(v,r)/np.linalg.norm(r)**3] #returns f(y,t) holding the info about our 6 coupled differential equations, 3 related to the Lorentz force with B and ro=m=vo=1; and 3 related to the definition of velocity



def solve(k,v,tol): #Integrates and reconstructs the trajectory numerically. The argument k: coupling constant, v: initial velocity vector, tol: relative tolerance of integrator    
    y0=np.r_[R0,v] #couples the arrays of initial position vector and initial velocity vector    
    
    a = solve_ivp( #a is the first integration, backward. resolve_ivp means solve initial value problem. It uses succesive evaluations of our differential equations to construct an approximation to r(t) and v(t)    
    rhs,#we indicate our differential equations so solve(k,v,tol) can use them to evaluate them    
    (0, T[0]), #integration interval     
    y0, #initial conditions    
    args=(k,), #integrator determines t and y in rhs = f(t,y). we give it the coupling constant    
    rtol=tol, #local acceptable error relative to the magnitude of the components of the solution    
    atol=tol/100, #arbitrary chosen, it establishes an absolute error scale, important when a component approaches zero    
    method='DOP853', #Runge-Kutta of order 8 with adaptative steps    
    t_eval=T[T<=0][::-1] #it sets the integration steps to be form 0 to -5
)     
    b=solve_ivp( #analogous commentary for b    
    rhs,    
    (0,T[-1]),    
    y0,    
    args=(k,),    
    rtol=tol,    
    atol=tol/100,    
    method='DOP853',    
    t_eval=T[T>=0]
)    
    if not(a.success and b.success): raise RuntimeError(a.message+' '+b.message) #verifies that the integration went accordingly, specially near the singularity. It guarantees that we harvest a complete solution
    y=np.concatenate((a.y[:,::-1],b.y[:,1:]),axis=1).T #reconstruction of the complete trajectory with a messy array manipulation, that yields a matrix in which each row contains the complete state of the particle an an instant t_i    
    return y[:,:3],y[:,3:],a.nfev+b.nfev #returns positions, velocities and computational costs



def exact(k,v): #Direct evaluation of the analytical solution of the equation of motion. Arguments k: coupling constant, v: initial velocity vector    
    w = np.linalg.norm(v) #initial speed    
    u = R0 @ v #initial radial velocity    
    l = np.linalg.norm(np.cross(R0, v)) #mechanical angular momentum magnitude    
    if l<1e-14 or k==0: return R0+T[:,None]*v #limit cases: 1. zero mech angular momentum, straight radial motion (velocity and position are parallel or antiparallel). 2. absence of magnetic interaction (k=0), straight radial motion. The return precisely yields a matrix containing in each row x_0 + t_i v_j    
    j=np.cross(R0,v)-k*R0; jn=np.linalg.norm(j); n=j/jn #total angular momentum with its direction   
    radius=np.sqrt(1+2*u*T+w*w*T*T) #radial distance analytical solution   
    phi=jn/l*(np.arctan((w*w*T+u)/l)-np.arctan(u/l)) #angular displacement analytical solution    
    p=n*(n@R0); a=R0-p; b=np.cross(n,a) #initial radial vector decomposition: the component parallel to the axis, the perpendicular component, the transversal direction    
    return radius[:,None]*(p+np.cos(phi)[:,None]*a+np.sin(phi)[:,None]*b) #returns the whole radial vector.



def diagnostics(k,v0,r,v): #Receives the result of the integrator and evaluates how well they satisfy the theoretical predictions. Arguments k: coupling constant, v_0: initial velocity, r: numerical positions, v: numerical velocities
    radius=np.linalg.norm(r,axis=1); rh=r/radius[:,None] #radial distance and unitary radial vector 
    L=np.cross(r,v); L0=np.cross(R0,v0); J=L-k*rh; J0=L0-k*R0 #calculation of angular momenta: mech angular momentum, initial mech angular momentum, total angular momentum, total initial angular momentum
    speed=np.linalg.norm(v,axis=1); w=np.linalg.norm(v0); jn=np.linalg.norm(J0); ln=np.linalg.norm(L0) #calculation of reference magnitudes: speed at an instant t, initial speed, initial total angular momentum, initial mechanical angular momentum
    es=np.abs(speed/w-1); ej=np.linalg.norm(J-J0,axis=1)/max(jn,1e-15) #conservation errors on speed and total angular momentum
    el=np.abs(np.linalg.norm(L,axis=1)-ln)/max(ln,1.) #conservation errors on mechanical angular momentum
    ec=np.abs(rh@J0+k)/max(jn,1e-15) #error on conical restriction
    er=np.linalg.norm(r-exact(k,v0),axis=1)/radius #error on exact analytic trajectory 
    et=np.abs(speed**2/w**2-1) #conservation error on kinetic energy
    return L,J,es,ej,el,ec,er,et #returns mechanical (variable) and total (constant) angular momentum, and all the previous errors

def save(fig,name): #To organize, save and close the figures
    fig.tight_layout(); fig.savefig(OUT/name,dpi=180); plt.close(fig)


def main(): #with all our defined functions these are the steps needed to be taken to reproduce the figures
    r,v,_=solve(K,V0,1e-11) #first numerical integration with rtol = 10e-11
    L,J,es,ej,el,ec,er,et=diagnostics(K,V0,r,v) #diagnostics evaluation
    j0=np.cross(R0,V0)-K*R0; jn=np.linalg.norm(j0); axis=-j0/jn #cone axis demonstration
    beta=np.arccos(K/jn) #half-angle
    print('A.1: k, theta0, J0, beta(deg):',K,np.rad2deg(TH),j0,np.rad2deg(beta))
    e1=R0-axis*(axis@R0); e1/=np.linalg.norm(e1); e2=np.cross(axis,e1) #orthonormal base construction: it eliminates the parallel component, normalizes, constructs the second perpendicular direction
    rho,phi=np.meshgrid(np.linspace(0,np.linalg.norm(r,axis=1).max(),65),np.linspace(0,2*np.pi,100))# creation of 2D grid: first array is the distance from the apex, the second is azimuthal angle
    cone=rho[...,None]*(np.cos(beta)*axis+np.sin(beta)*(np.cos(phi)[...,None]*e1+np.sin(phi)[...,None]*e2)) #mathematical parametrization of the cone
    # Two views: original Cartesian coordinates and cone-aligned coordinates.
    Q=np.column_stack((e1,e2,axis)) #creates a matrix using the given vectors as columns
    # A.1: creation of the figure.
    fig=plt.figure(figsize=(13,6.5)) #generation of figure
    for i,transform in enumerate((np.eye(3),Q)): #loop over coordinate system
        ax=fig.add_subplot(1,2,i+1,projection='3d') #subplot representing the axis system to be drawn in each iteration
        c=cone@transform; rr=r@transform; aa=exact(K,V0)@transform #transformation of data to the same coordinate system
        ax.plot_surface(*c.transpose(2,0,1),alpha=.09,color='steelblue',shade=False) #draws the surface of the cone
        # Generators and cross sections make the apex and cone shape explicit.
        for j in np.linspace(0,98,16,dtype=int): #the generator: a straight line that goes from the origin and extends over the surface of the cone, fixing an angle
            ax.plot(*c[j,:,:].T,color='steelblue',alpha=.65,lw=.8)
        for j in np.linspace(0,64,8,dtype=int)[1:]: #circular sections, fixing a distance form the apex
            ax.plot(*c[:,j,:].T,color='steelblue',alpha=.65,lw=.8)
        ax.plot(*rr.T,color='crimson',lw=2.8,label='Numerical trajectory',zorder=10) #draws the numerical trajectory
        ax.plot(*aa[::70].T,'k.',ms=3,label='Analytic samples',zorder=11)#draws the analytic trajectory
        ax.scatter(0,0,0,color='black',s=35,label='Monopole',zorder=12) #location of the monopole
        ax.scatter(*(R0@transform),color='green',s=35,label='Initial point',zorder=12) #initial position of the charge
        ax.plot(*(np.array([np.zeros(3),axis*rho.max()])@transform).T,':',color='black',label='Cone axis') #draws the cone axis
        pts=np.vstack((c.reshape(-1,3),rr)); mid=(pts.max(0)+pts.min(0))/2; half=np.ptp(pts,axis=0).max()/2*1.05 #determination of the spatial extension of the figure
        ax.set(xlim=(mid[0]-half,mid[0]+half),ylim=(mid[1]-half,mid[1]+half),zlim=(mid[2]-half,mid[2]+half)) #equal limits to all degrees of freedom
        ax.set_box_aspect((1,1,1)); ax.set_proj_type('ortho') #proportions and projections
        ax.set(xlabel="x" if i==0 else "x'",ylabel="y" if i==0 else "y'",zlabel="z" if i==0 else "z'") #axis labels
        ax.view_init(elev=12 if i==0 else 5,azim=0 if i==0 else -65) #camera or observation point orientation
        ax.set_title('Original coordinates' if i==0 else 'Cone-aligned coordinates') #title and leyend of the figure
        if i==1: ax.legend(loc='upper left',fontsize=8)
    fig.suptitle(f'Charge-monopole trajectory: cone half-angle = {np.rad2deg(beta):.3f} degrees') #saving and validation
    save(fig,'A1_cone.png')
    print('A.1 max cone residual, relative orbit error:',ec.max(),er.max()) #first error checks conic geometry, second the whole dynamic trajectory
    # A.2: conservation and nonconservation.
    fig,axs=plt.subplots(2,2,figsize=(11,7))# creation of four subplots
    axs[0,0].plot(T,np.linalg.norm(v,axis=1)); axs[0,0].set_title('Speed') #particle speed
    for i,c in enumerate('xyz'):
        axs[0,1].plot(T,J[:,i],label='J'+c); axs[1,0].plot(T,L[:,i],label='L'+c) #angular momenta components
    axs[0,1].legend(); axs[1,0].legend(); axs[0,1].set_title('Total angular momentum'); axs[1,0].set_title('Mechanical angular momentum') #title and legend
    for arr,label in [(es,'speed'),(ej,'J vector'),(el,'|L|'),(et,'energy'),(ec,'cone')]: axs[1,1].semilogy(T,np.maximum(arr,1e-17),label=label) #loop over the errors
    axs[1,1].legend(); axs[1,1].set_title('Conservation errors (floor 1e-17)') #title and legend
    for ax in axs.flat: ax.set_xlabel('Dimensionless time'); ax.grid(alpha=.3) # configuration of the figures, to each figure we add a time tag and a grid
    save(fig,'A2_conservation.png') #save
    print('A.2 max errors speed,J,|L|,energy:',*[a.max() for a in (es,ej,el,et)]) #maximum errors 
    print('A.2 max mechanical vector change:',np.linalg.norm(L-np.cross(R0,V0),axis=1).max()) #non-conservation of mechanical angular momentum
    # A.3: tolerance convergence on identical time samples.
    rows=[] #creation of an empty list
    for tol in TOLS: #tolerances loop
        rr,vv,n=solve(K,V0,tol); d=diagnostics(K,V0,rr,vv) #new integration and diagnostics. here the result n: number of evaluations of the differential equation is saved
        rows.append([tol,n,*[a.max() for a in d[2:]]]) #construction of each row, choosing the array of our six errors, taking their max and then considering the tol and n
    rows=np.array(rows); header='rtol,nfev,speed,J_vector,L_norm,cone,orbit,energy' #transformation of the list to a matrix
    np.savetxt(OUT/'A3_convergence.csv',rows,delimiter=',',header=header,comments='') #results export
    print(header); print(rows) #table print
    fig,ax=plt.subplots(figsize=(8,5)) #creation of figure
    for i,label in enumerate(header.split(',')[2:],2): ax.loglog(rows[:,0],np.maximum(rows[:,i],1e-17),'o-',label=label) #automatic selection of the columns, obtaining rtol, nfev, speed, J, L, cone, orbit, energy
    ax.set(xlabel='rtol (atol=rtol/100)',ylabel='Maximum error'); ax.legend(); ax.grid(True,which='both',alpha=.25); save(fig,'A3_convergence.png') #final configuration
    # All four validation criteria repeated for limiting cases at two tolerances.
    # Use a slow radial speed so backward integration avoids the singularity.
    # choose a slow radial speed so backward integration never hits the origin.
    cases=[('zero coupling',0.,V0),('weak coupling',1e-3,V0),('strong coupling',10.,V0),('negative coupling',-K,V0),('radial',K,np.array([0.,0.,.1]))] #limiting cases, each element(case) containing name, coupling and initial_velocity
    print('LIMITS: case,rtol,beta_deg,speed,J,Lnorm,cone,orbit,energy')
    for name,k,v0 in cases: #loop over the limiting cases[ with different tolerances]
        for tol in (1e-6,1e-10):
            rr,vv,_=solve(k,v0,tol); d=diagnostics(k,v0,rr,vv) #once agian, integration and validation
            beta0=np.rad2deg(np.arctan2(np.linalg.norm(np.cross(R0,v0)),abs(k))) #calculation of the half-angle
            print(name,tol,beta0,*[a.max() for a in d[2:]])
    print('Results saved to',OUT)

if __name__=='__main__': main()
