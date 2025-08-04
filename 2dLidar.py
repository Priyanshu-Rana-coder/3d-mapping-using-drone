from rplidar import RPLidar
import numpy as np
import pandas as pd
PORT_NAME = 'COM3'  # Use '/dev/ttyUSB0' on Linux

lidar = RPLidar(PORT_NAME)

try:
    for scan in lidar.iter_scans():

        for quality, angle, distance in scan:
            if quality > 50:
                x_coord= distance * np.cos(np.deg2rad(angle))
                y_coord = distance * np.sin(np.deg2rad(angle))
                arr=np.array([[x_coord,y_coord]])
                df = pd.DataFrame(arr, columns=['x_coord', 'y_coord'])
                df.to_csv(r'C:\Users\OMEN\Desktop\Skills\python\Open3d\Final Project\Result.csv', mode='a', header=False, index=False)
finally:
    lidar.stop()
    lidar.disconnect()