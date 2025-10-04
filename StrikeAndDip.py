import numpy as np

def StrikeAndDip(values = None):
    #Initialize points
    if not values:
        P1 = np.array(list(map(float, input("Enter point P1 coordiates in format x y z: ").split())))
        P2 = np.array(list(map(float, input("Enter point P2 coordiates in format x y z: ").split())))
        P3 = np.array(list(map(float, input("Enter point P3 coordiates in format x y z: ").split())))
    else:
        P1 = np.array(values[0])
        P2 = np.array(values[1])
        P3 = np.array(values[2])

    #Print the 3 points
    print("P1" + str(P1))
    print("P2" + str(P2))
    print("P3" + str(P3))

    #Sort points by z to be in the order provided
    temp = np.array((P1, P2, P3))
    temp = temp[temp[:,2].argsort()]
    P3, P1, P2 = temp

    #If z2 = z3 then all points are same height, no need to do calculation
    if P2[2] == P3[2]:
        strike = 0
        dip = 0
    else:
        #Find point D(xD, yD, zD) = P2P3 intersect z = z1
        if P1[2] == P2[2]:
            D = P2
        elif P1[2] == P3[2]:
            D = P3
        else:
            xD = (P1[2] - P3[2])*(P2[0] - P3[0])/(P2[2] - P3[2]) + P3[0]
            yD = (P1[2] - P3[2])*(P2[1] - P3[1])/(P2[2] - P3[2]) + P3[1]
            zD = P1[2]
            D = np.array((xD, yD, zD))

        #Find strike
        if D[0] == P1[0]:
            strike = 0
        else:
            strike = np.pi/2 - np.arctan((D[1] - P1[1])/(D[0] - P1[0]))

        #Find d = distance from line P1D to point P2_=(x2, y2, z1)
        if P1[2] == P2[2]:
            P1_ = np.array((P1[0], P1[1], P3[2]))
            D_ = np.array((D[0], D[1], P3[2]))
            vec1 = P3 - P1_
            vec2 = D_ - P1_
        else:
            P2_ = np.array((P2[0], P2[1], P1[2]))
            vec1 = P2_ - P1
            vec2 = D - P1
        d = np.linalg.norm(np.cross(vec1, vec2))/np.linalg.norm(vec2)

        #Find dip
        if P1[2] == P2[2]:
            dip = np.arctan((P2[2] - P3[2])/d)
        else:
            dip = np.arctan((P2[2] - P1[2])/d)

        #Convert answer to degrees
        strike = np.degrees(strike)
        dip = np.degrees(dip)

    #Print results
    print("Strike: " + str(strike))
    print("Dip: " + str(dip))

    return {"strike": strike, "dip": dip}

if __name__ == "__main__":
    StrikeAndDip()