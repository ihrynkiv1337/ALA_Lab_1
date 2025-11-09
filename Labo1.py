import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
#Task 1
def stretch(X,a,b):
    copy = X.copy()
    transformation_matrix = np.array([[a,0],[0,b]])
    result = copy @ transformation_matrix
    return result, transformation_matrix

def plot(X_orig, X_transformed, title="Plotting of transformations"):
    plt.figure(figsize=(6, 6))
    plt.plot(X_orig[:, 0], X_orig[:, 1], 'bo--', alpha=0.5)
    plt.plot(X_transformed[:, 0], X_transformed[:, 1], 'ro-')
    plt.axhline(0, c='black', lw=0.5)
    plt.axvline(0, c='black', lw=0.5)
    plt.grid(True, linestyle=':')
    plt.gca().set_aspect('equal', adjustable='box')
    plt.legend()
    plt.title(title)

    all_points = np.vstack((X_orig, X_transformed))
    min_val = np.min(all_points) - 1
    max_val = np.max(all_points) + 1
    plt.xlim(min_val, max_val)
    plt.ylim(min_val, max_val)

    plt.show()

def shear(X,a,b):
    copy = X.copy()
    transformation_matrix = np.array([[1,b],[a,1]])
    result = copy @ transformation_matrix
    return result, transformation_matrix

def reflection(X,a,b):
    copy = X.copy()
    transformation_matrix = np.identity(2)
    if a == 1 and b == 0:
        transformation_matrix = np.array([[1, 0], [0, -1]])
        title = "Відбиття відносно осі OX"
    elif a == 0 and b == 1:
        transformation_matrix = np.array([[-1, 0], [0, 1]])
        title = "Відбиття відносно осі OY"
    elif a == 1 and b == 1:
        transformation_matrix = np.array([[0, 1], [1, 0]])
        title = "Відбиття відносно лінії y=x"
    res = copy @ transformation_matrix
    return res, transformation_matrix, title

def rotation (X, teta):
    copy = X.copy()
    sin_teta = np.sin(teta)
    cos_teta = np.cos(teta)
    
    transformation_matrix = np.array([[cos_teta, sin_teta], [-sin_teta, cos_teta]])
    res = copy @ transformation_matrix
    return res, transformation_matrix

Fig1 = np.array([
    [0, 0],
    [1, 0],
    [1, 1],
    [0, 1],
    [0, 0]
])
a_stretch = 5
b_stretch = 2
a_shear = 2
b_shear = 3
a_reflect = 0
b_reflect = 1

angle = 12
to_radians = np.deg2rad(angle)
X_stretched, T_stretch = stretch(Fig1, a_stretch, b_stretch) #stretching
X_sheared, T_shear = shear(Fig1, a_shear, b_shear) # shearing
X_reflected, T_reflect, reflect_name = reflection(Fig1, a_reflect, b_reflect) # reflection
X_rotated, T_rotation = rotation(Fig1, to_radians) # rotation
print("\nОригінальна матриця фігури")
print(Fig1)

plot(Fig1, X_stretched, title=f"Розтяг з a={a_stretch}, b={b_stretch}")
print("\nМатриця результату розтягу")
print(X_stretched)

plot(Fig1, X_sheared, title=f"Зсув з a = {a_shear}, b = {b_shear}")
print("\nМатриця результату зсуву")
print(X_sheared)

plot(Fig1, X_reflected, title=reflect_name)
print(f"Матриця результату відбиття ({reflect_name})")
print(X_reflected)
print("Матриця перетворення :\n", T_reflect)

plot(Fig1, X_rotated, title=f"Обертання на {angle}° проти годинникової стрілки")
print(f"Матриця результату обертання на {angle}°")
print(X_rotated)
print("Матриця перетворення :\n", T_rotation.round(4))
#Task2

Fig2 = np.array([
    [0, 0],
    [0, 3],
    [1, 3],
    [1, 1],
    [2, 1],
    [2, 0],
    [0, 0]
])

X_orig = Fig2

a_stretch, b_stretch = 2.1, 0.6
a_shear, b_shear = 0.7, 0.6
angle_deg = 40
angle_rad = np.deg2rad(angle_deg)

_, T_stretch = stretch(X_orig, a_stretch, b_stretch)
_, T_shear = shear(X_orig, a_shear, b_shear)
_, T_rotation = rotation(X_orig, angle_rad)

T_combo_1 = T_stretch @ T_shear @ T_rotation
X_combo_1 = X_orig @ T_combo_1

T_combo_2 = T_rotation @ T_shear @ T_stretch
X_combo_2 = X_orig @ T_combo_2

T_combo_3 = T_shear @ T_stretch @ T_rotation
X_combo_3 = X_orig @ T_combo_3

print("\nКомбінація 1: Stretch -> Shear -> Rotation")
print(np.round(T_combo_1, 4))
plot(X_orig, X_combo_1, "Комбінація 1: Stretch -> Shear -> Rotation")


print("\nКомбінація 2: Rotation -> Shear -> Stretch")
print(np.round(T_combo_2, 4))
plot(X_orig, X_combo_2, "Комбінація 2: Rotation -> Shear -> Stretch")

print("\nКомбінація 3: Shear -> Stretch -> Rotation")
print("Фінальна матриця (T_shear @ T_stretch @ T_rotation):")
print(np.round(T_combo_3, 4))
plot(X_orig, X_combo_3, "Комбінація 3: Shear -> Stretch -> Rotation")


print("\nВисновок (Task 2)")
print("Так, фінальний результат залежить від порядку трансформацій")
print("Зміна порядку операцій призводить до різних кінцевих матриць")
print("Множення матриць не є комутативним")
#part 2

#Task 3
path = "cup_0015.off" 
def read_off(file_name: str):
    with open(file_name, 'r') as f:
        if 'OFF' != f.readline().strip():
            raise ValueError('Not a valid OFF header')
        
        n_verts, n_faces, _ = map(int, f.readline().strip().split())
        points = [list(map(float, f.readline().strip().split())) for i in range(n_verts)]
        grani = [list(map(int, f.readline().strip().split()[1:])) for i in range(n_faces)]
        
        return np.array(points), grani

def plot_off(points, grani, title="3D Модель"):
    figure = plt.figure(figsize=(8, 8))
    axis = figure.add_subplot(111, projection='3d')
    
    mesh = Poly3DCollection([points[face] for face in grani], alpha=0.3, edgecolor='k')
    axis.add_collection3d(mesh)
    
    axis.scatter(points[:, 0], points[:, 1], points[:, 2], s=2, c='r')
    
    axis.set_xlabel("X")
    axis.set_ylabel("Y")
    axis.set_zlabel("Z")
    axis.set_title(title)
    
    all_coords = points.flatten()
    min_val, max_val = np.min(all_coords), np.max(all_coords)
    axis.set_xlim([min_val, max_val])
    axis.set_ylim([min_val, max_val])
    axis.set_zlim([min_val, max_val])
    
    plt.show()


def rotate_xy(points, teta):
    copy = points.copy()
    sins = np.sin(teta)
    coss = np.cos(teta)
    
    transform_matrix = np.array([[coss, sins, 0],[-sins,coss, 0],[0,0,1]])
    result = copy @ transform_matrix
    return result, transform_matrix


def rotate_yz(points, teta):
    copy_of_points = points.copy()
    sins = np.sin(teta)
    coss = np.cos(teta)
    
    transform_matrix = np.array([[1, 0,0], [0, coss,  sins ],[0, -sins, coss ]])
    result = copy_of_points @ transform_matrix
    return result, transform_matrix


def rotate_xz(points, teta):
    copy_of_points = points.copy()
    sins = np.sin(teta)
    coss = np.cos(teta)
    
    transform_matrix = np.array([[coss,  0, sins ], [0,1,0], [-sins, 0, coss ]])
    result = copy_of_points @ transform_matrix
    return result, transform_matrix


#Task 4

points, grani = read_off(path)
plot_off(points, grani, title="Origin model")

print("\nTask 3. Axes Rotation")
deg = 70
ang_rad = np.deg2rad(deg)

points_xy, matrix_xy = rotate_xy(points, ang_rad)
print(f"\nRotating Matrix XY(around Z) on {deg}°:")
print(np.round(matrix_xy, 3))
plot_off(points_xy, grani, title=f"Rotation XY on {deg}°")

points_yz, matrix_yz = rotate_yz(points, ang_rad)
print(f"\nRotating Matrix YZ(around X) on {deg}°:")
print(np.round(matrix_yz, 3))
plot_off(points_yz, grani, title=f"Rotating YZ on {deg}°")

points_xz, matrix_xz = rotate_xz(points, ang_rad)
print(f"\nRotating Matrix XZ(around Y) on {deg}°:")
print(np.round(matrix_xz, 3))
plot_off(points_xz, grani, title=f"Rotating XZ on {deg}°")
_, A = rotate_xy(points, np.deg2rad(30))
_, B = rotate_yz(points, np.deg2rad(60))
_, C = rotate_xz(points, np.deg2rad(90))

end_matr = A @ B @ C
final_points = points @ end_matr

print(f"Final Composition Matrix (XY -> YZ -> XZ:")
print(np.round(end_matr, 3))
plot_off(final_points, grani, title="Composition: XY -> YZ -> XZ")