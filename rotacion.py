import numpy as np


def rot_x(x, y, z, theta):
    '''
    Descripcion:
        Rotar un punto en el espacio 3D alrededor del eje X por un angulo dado

    Parameters:
        x (float): coordenada en el eje X del punto
        y (float): coordenada en el eje Y del punto
        z (float): coordenada en el eje Z del punto
        theta (float): ángulo de rotación en radianes

    Returns:
        numpy.ndarray: vector rotado como array de dimension (3,)
    '''
    p = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])
    return R @ p


def rot_y(x, y, z, theta):
    '''
    Descripcion:
        Rotar un punto en el espacio 3D alrededor del eje Y por un angulo dado

    Parameters:
        x (float): coordenada en el eje X del punto
        y (float): coordenada en el eje Y del punto
        z (float): coordenada en el eje Z del punto
        theta (float): angulo de rotacion en radianes

    Returns:
        numpy.ndarray: vector rotado como array de dimension (3,)
    '''
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R @ p


def rot_z(x, y, z, theta):
    '''
    Descripcion:
        Rotar un punto en el espacio 3D alrededor del eje Z por un angulo dado

    Parameters:
        x (float): coordenada en el eje X del punto
        y (float): coordenada en el eje Y del punto
        z (float): coordenada en el eje Z del punto
        theta (float): angulo de rotacion en radianes

    Returns:
        numpy.ndarray: vector rotado como array de dimension (3,)
    '''
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R @ p


def rotar(x, y, z, theta, axis):
    '''
    Descripcion:
        Rotar un punto en el espacio 3D alrededor de un eje especificado

    Parameters:
        x (float): coordenada en el eje X del punto
        y (float): coordenada en el eje Y del punto
        z (float): coordenada en el eje Z del punto
        theta (float): angulo de rotacion en radianes
        axis (str): eje de rotacion; puede ser 'x', 'y' o 'z'

    Returns:
        numpy.ndarray: vector rotado como array de dimension (3,)
    '''
    if axis == 'x':
        return rot_x(x, y, z, theta)
    elif axis == 'y':
        return rot_y(x, y, z, theta)
    elif axis == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'.")
