"""Charge-monopole field angular momentum, cylindrical quadrature.
Run: python simulation_B.py  (requires numpy, scipy, matplotlib).
All printed angular momenta are normalized by kappa = mu0*q*qm/(4*pi).
"""

"""Libraries"""
import numpy as np
from scipy.special import roots_legendre
import matplotlib.pyplot as plt



def panels(length, scale): #divides the domain of integration in steps that grow geometrically. That way we get more resolution near the charge and monopole and less far away from them
    edges = [0.0] #a list that contains the boundaries of integration intervals
    x = scale #first boundary 
    while x < length: #as long as the boundary is less than the limit of integration, it keeps building intervals
        edges.append(x) #adds current boundary to the list
        x *= 2.0 #construction of the geometric sequence
    edges.append(length) #once the loops is over we add the exact integration limit
    return np.asarray(edges) #returns list as array 


def nodes(edges, n): #calculates the nodes and weights of Gauss-Legendre in each subinterval of panels()
    t, w = roots_legendre(n) #nodes and weights of the n-th Legendre polynomial
    a, b = edges[:-1], edges[1:] #identification of the borders of each panel
    mid, half = (a+b)/2, (b-a)/2 #lineal transformation needed for Gauss-Legendre
    return (mid[:, None]+half[:, None]*t).ravel(), (half[:, None]*w).ravel() #calculates transformed nodes and weights


def integrate(d, R, n, nphi=64, kappa=1.0): #calculates em angular momentum components and em lineal momentum components. Arguments d: electric charge position in z-axis, R: integration spatial cutoff, n: Gauss-Legendre nodes, nphi: azimuthal integration points, k: coupling constant
    """Integrate over 0 <= rho <= R, -R <= z <= R, all phi.
    n: quadrature order per panel per coordinate; R > |d| > 0.
    Returns L (normalized by kappa when the default kappa=1 is used),
    d_abs * P for the optional linear momentum check, and node counts.
    """
    s = abs(d) #parameter validation, it avoids d = 0 (singular limit not treatable with the same variable change) and that the electric charge is outside the integration domain
    if not (0 < s < R):
        raise ValueError('Require 0 < abs(d) < R.')
    # Work in units of |d|. Both singular points are panel boundaries.
    C = R/s #transformation to adimmensional coordinates
    er = panels(C, 1.0) #radial edges, the boundaries of the radial panels
    ez = np.concatenate((-panels(C, 1.0)[:0:-1], [0., .5, 1.], 
                         1.0+panels(C-1.0, 1.0)[1:])) #axial edges, the boundaries of the axial panels; it considers three regions:below the electric charge, between the charges andabove the electric charge
    u, wu = nodes(er, n) #nodes and weights related to the radial panels
    w, ww = nodes(ez, n) #nodes and weights related to the axial panels
    U, W = u[:, None], w[None, :] #grid creation
    # Reflect z for a charge below the origin. D is in scaled units.
    Z = np.sign(d)*W #separation sign, so we can reflect the positions of charge and monopole
    D = (U**2+Z**2)**1.5 * (U**2+(Z-np.sign(d))**2)**1.5 #calculates the denominator of the integrand
    weight = wu[:, None]*ww[None, :] #2D weights
    # Integrate rho and z, including cylindrical Jacobian, then phi.
    A = kappa*np.sign(d)/(4*np.pi)*np.sum(weight*U**2*Z/D) #radial contribution integrated over the meridional plane, related to L_x and L_y. Transversal angular momentum 
    B = -kappa*np.sign(d)/(4*np.pi)*np.sum(weight*U**3/D) #Related to L_z. Axial angular momentum
    G = -kappa*np.sign(d)/(4*np.pi)*np.sum(weight*U**2/D) #Related to em azimuthal lineal momentum 
    phi = 2*np.pi*(np.arange(nphi)+0.5)/nphi #integration over the azimuthal coordinate
    dphi = 2*np.pi/nphi
    c, sn = dphi*np.sum(np.cos(phi)), dphi*np.sum(np.sin(phi)) #evaluation of trigonometrical integrals
    L = np.array([A*c, A*sn, B*dphi*nphi]) #construction of total angular momentum vector
    # g_phi * phi_hat, with phi_hat=(-sin(phi),cos(phi),0).
    sP = np.array([-G*sn, G*c, 0.0]) #construction of em lineal momentum
    return L, sP, (len(u), len(w)) #returns em angular and linear momentum with the number of nodes for coordinate


def main():
    print('1. Cartesian components and linear momentum check (d=1, R=1024, n=128)') #first point of sim B
    L, sP, shape = integrate(1., 1024., 128) #we execute integrate for d=1, R=1024 and N=128. Chosen arbitrarily in a way that discrtization and truncation error be small
    print('L =', L, '   |d| P =', sP, '   grid =', shape)
    print('2. Separation study: fixed physical R=1024, n=96') #second point of sim B
    ds = np.array([0.25, 0.5, 1., 2., 4.]) #defines the separations to have a nice range of distances
    vals, extrap = [], [] #list creation: val contains the direct results of the numerical integration, extrap contains the results after application of an extrapolation that reduces cutoff error
    for d in ds: #for each separation ds
        L, _, _ = integrate(d, 1024., 96) #integrates with R=1024, n=128
        vals.append(L[2]) #extracts axial component
        coarse = integrate(d, 512., 96)[0][2] #Richardson extrapolation
        extrap.append(2*L[2]-coarse)
        print(f'{d:7g}  {L[2]: .10f}  {abs(L[2]+1):.6e}  extrap={extrap[-1]: .12f}') #results printing
    print('3a. Resolution study: d=1, R=16 (fixed cutoff)') #third point of sim B
    ns = np.array([4, 8, 16, 32, 64, 128]) #resolution array to study convergency laws in the form n^-p
    ref = integrate(1., 16., 256)[0][2] #we put a reference solution with a superior resolution
    griderr = [] #resolution error calculation
    for n in ns:
        L, _, shape = integrate(1., 16., n)
        griderr.append(abs(L[2]-ref))
        print(f'{n:4d} {shape!s:15s} {L[2]: .10f} {griderr[-1]:.6e}')
    print('reference at n=256:', ref)
    print('3b. Cutoff study: d=1, n=96') #now it fixes d and n, it varies cutoff domain R 
    Rs = np.array([4, 8, 16, 32, 64, 128, 256, 512, 1024]) #cutoff domain array
    errs = [] #list to contain errors
    for R in Rs:
        L, _, _ = integrate(1., R, 96) #calculates errors related to the cutoff domain
        errs.append(abs(L[2]+1))
        print(f'{R:5d}  {L[2]: .10f}  {errs[-1]:.6e}')
    print('Sign and zero-charge checks:', integrate(-1., 16., 64)[0], #limiting cases check: opposite sign for charge position reflection, absence of charge or monopole, opposite sign for charge or  monopole
          integrate(1., 16., 64, kappa=0.)[0],
          integrate(1., 16., 64, kappa=-1.)[0])
    fig, ax = plt.subplots() #remaining code related to the creation of the figures regarding independence of the separation distance with extrapolated and analytic results; resolution convergence; cutoff convergence
    ax.plot(ds, vals, 'o-', label='Numerical, fixed R=1024')
    ax.plot(ds, extrap, 's', label='Cutoff-extrapolated')
    ax.axhline(-1., ls='--', label='Analytic')
    ax.set(xlabel='Separation d', ylabel=r'$L_z/\kappa$'); ax.legend(); ax.grid(alpha=.3)
    fig.tight_layout(); fig.savefig('B_separation.png', dpi=200)
    fig, ax = plt.subplots()
    ax.loglog(ns, griderr, 'o-')
    ax.set(xlabel='Gauss nodes per panel n', ylabel='Absolute grid error'); ax.grid(True, which='both', alpha=.3)
    fig.tight_layout(); fig.savefig('B_grid.png', dpi=200)
    fig, ax = plt.subplots()
    ax.loglog(Rs, errs, 'o-', label='Numerical')
    ax.loglog(Rs, errs[0]*Rs[0]/Rs, '--', label=r'$1/R$ reference')
    ax.set(xlabel='Cutoff R/d', ylabel=r'$|L_z/\kappa+1|$'); ax.legend(); ax.grid(True, which='both', alpha=.3)
    fig.tight_layout(); fig.savefig('B_cutoff.png', dpi=200)
    plt.show()


if __name__ == '__main__':
    main()
