
def rk4_step(f, t, y, dt):
    # Evaluate the four slopes
    k1 = f(t, y)
    k2 = f(t + dt/2, y + dt*k1/2)
    k3 = f(t + dt/2, y + dt*k2/2)
    k4 = f(t + dt, y + dt*k3)

    # Compute the next state using the weighted average of the slopes
    y_new =  y + dt/6 * (k1 + 2*k2 + 2*k3 + k4)

    return y_new