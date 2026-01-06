"""
errors.py

Discrete Mathematics - IMAT
ICAI, Universidad Pontificia Comillas
Group: GP02B

Members:
    - Jorge Ibinarriaga Robles
    - Miguel Angel Huamani Salinas
    
Description:
Custom error classes for modular arithmetic operations.
"""

class IncompatibleEquationError(Exception):
    pass

class NoSolutionError(Exception):
    '''
    Returns an error if the requested problem has no solution
    '''
    pass
