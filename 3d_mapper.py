import open3d as o3d
import numpy as np
#this is the real source of file
#ply=o3d.io.read_point_cloud(r"Final Project\Final_ply.ply")
ply=o3d.io.read_point_cloud(r"Final Project\room_with_table_chair_person.ply")
downpcd=ply.voxel_down_sample(voxel_size=0.03)
o3d.visualization.draw_geometries([downpcd])