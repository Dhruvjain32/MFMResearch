import numpy as np

def H_prism(x, y, z , w, h, M = 1.0):

    """Calculate the magnetic field produced by a rectangular prism's charges.

    The prism is centered at the origin with a square cross-section of width `w`
    and a height of `h`. All lengths must use the same units; `H` is returned
    in the same units as `M`.


    Args:
    -----
    x : float or np.ndarray
        x-position(s) where the magnetic field is measured.
    y : float or np.ndarray
        y-position(s) where the magnetic field is measured.
    z : float or np.ndarray
        z-position(s) where the magnetic field is measured.
    w : float
        Width of the prism (along both x and y axes).
    h : float
        Height of the prism (along the z axis).
    M : float, optional
        Magnetization of the prism. Default is 1.0.

    Returns:
    --------
    Hx : float or np.ndarray
        x-component of the magnetic field at (x, y, z).
    Hy : float or np.ndarray
        y-component of the magnetic field at (x, y, z).
    Hz : float or np.ndarray
        z-component of the magnetic field at (x, y, z).
    """

    # Initialize running totals for H
    # Hx: How much it points along x
    # Hy: How much it points along y
    # Hz: How much it points up or down (+ or -)
    Hx, Hy, Hz = 0.0, 0.0, 0.0

    # Iterating over each corner in the prism, as the charges can be quickly summed by looking at 
    # the corners. 
    for sx in [-1, 1]:
        for sy in  [-1, 1]:
            for sz in [-1, 1]:

                # Define where our point is measured, and how far away it is from the corner of 
                # the prism.
                X = x - sx * (w / 2)
                Y = y - sy * (w / 2)
                Z = z - sz * (h / 2)
                R = np.sqrt(X**2 + Y**2 + Z**2)

                # To avoid division by zero, we replace any zero values in Z with 1.0 for the 
                # purpose of calculating the arctangent term. We then compute the arctangent 
                # term and set it to zero where Z is zero to avoid undefined behavior.
                safe_Z = np.where(Z == 0, 1.0, Z)    
                term = np.arctan((X * Y) / (safe_Z * R))
                term = np.where(Z == 0, 0.0, term)

                # The sign of the contribution from each corner
                sign = sx * sy * sz

                # Update the magnetic field components based on the contributions from 
                # each corner of the prism.
                Hx += sign * np.log(Y + R)
                Hy += sign * np.log(X + R)
                Hz += sign * term

    # Scale the magnetic field components by the magnetization and a constant factor.
    Hx *= -(M / (4 * np.pi))
    Hy *= -(M / (4 * np.pi))
    Hz *= M / (4 * np.pi)

    # Return the computed magnetic field components at the specified point (x, y, z).
    return Hx, Hy, Hz

def H_two(x, y, z, x0, y0, M1, M2, w=1, h=1):
    """ Calculate the total magnetic field produced by two identical prisms.

    The first prism is centered at the origin (0, 0, 0), and the second prism 
    is centered at (x0, y0, 0).


    Args:
    -----
    x : float or np.ndarray
        x-position(s) where the magnetic field is measured.
    y : float or np.ndarray
        y-position(s) where the magnetic field is measured.
    z : float or np.ndarray
        z-position(s) where the magnetic field is measured.
    x0 : float
        x-coordinate of the second prism's center.
    y0 : float
        y-coordinate of the second prism's center.
    M1 : float
        Magnetization of the first prism (at the origin).
    M2 : float
        Magnetization of the second prism (at x0, y0).
    w : float, optional
        Width of both prisms. Default is 1.0.
    h : float, optional
        Height of both prisms. Default is 1.0.

    Returns:
    --------
    Hx_total : float or np.ndarray
        Total x-component of the magnetic field at (x, y, z).
    Hy_total : float or np.ndarray
        Total y-component of the magnetic field at (x, y, z).
    Hz_total : float or np.ndarray
        Total z-component of the magnetic field at (x, y, z).
    """

    # Calculate magnetic field contributions from both prisms
    Hx1, Hy1, Hz1 = H_prism(x, y, z, w, h, M1)
    Hx2, Hy2, Hz2 = H_prism(x - x0, y - y0, z, w, h, M2)

    # Sum contributions from both prisms to get total magnetic field components
    Hx_total = Hx1 + Hx2
    Hy_total = Hy1 + Hy2
    Hz_total = Hz1 + Hz2

    return Hx_total, Hy_total, Hz_total
