"""Executable demonstration: Wronskian."""

import numpy as np


def main():
    print("Wronskian")
    print("W(y1,y2)=y1 y2'-y2 y1'")
    x=0.7; y1,y2=np.exp(x),np.exp(-x); yp1,yp2=np.exp(x),-np.exp(-x); print('W(e^x,e^-x)=',y1*yp2-y2*yp1)


if __name__ == "__main__":
    main()

