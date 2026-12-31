import math
from scipy.integrate import quad

# Testing values
# 0.40 m as body diameter
# 0.5 m and 10 kg for the Fins  .
# 1.4 m and 28 kg for the Engine .
# 3 m and 32 kg for the Lower tank .
# 4.4 m and 24 kg for the Upper tank .
# 4.8 m and 6 kg for the Avionics . 
# 5.8 m and 18 kg for the Payload .
# 6.6 m and 12 kg for the Nose cone .
# Height is cumulative measurement of all previous components added to the starting point of one component .


Nose_surface_area = 0
Exposed_cylinder_area = 0
Total_surface_area = 0

Q = 4
Cm = 0
Cg = 0
Total_height = 0
Total_mass = 0

Nose_type = str(input(" Enter the nose geometry shape for the rocket it could be either (Conical) , (Hemispherical) , (Long eliptical) , (Parabolic) , (Tangent ogive) , (Haack series) exactly paste in one of these cone types without parentheses : "))
if Nose_type == "Conical" :
    print(" * Conical nose is being used for the rocket:")
elif Nose_type == "Hemispherical" :
    print(" * Hemispherical nose is being used for the rocket:")
elif Nose_type == "Long eliptical" :
    print(" * Long eliptical nose is being used for the rocket:")
elif Nose_type == "Parabolic" :
    print(" * Parabolic nose is being used for the rocket:")
elif Nose_type == "Tangent ogive" :
    print(" * Tangent ogive nose is being used for the rocket:")
elif Nose_type == "Haack series" :
    print(" * Haack series nose is being used for the rocket:")


    
Body_diameter = float(input("Enter the diameter of the main body of the rocket (m) : "))


Fins_height = float(input("Enter the height of the fins component starting from the bottom at 0 m (metres) : "))
Fins_mass = float(input("Enter the mass of the fins component in kg (kilograms) : "))
Fins_distance =float( Fins_height + 0 )
Fins_midpoint =float( Fins_distance / 2 )
Fins_moment = float(Fins_mass * Fins_midpoint )
print (f" * {Fins_midpoint:.3f} m is the midpoint of the component")

Engine_height = float(input(f"Enter the height of the engine component starting from the bottom at 0 m (metres) the previous height is included in this measurement  : "))
Engine_mass = float(input("Enter the mass of the engine component in kg (kilograms) : "))
Engine_distance =float( Engine_height + Fins_height )
Engine_midpoint =float( Engine_distance / 2 )
Engine_moment = float( Engine_mass * Engine_midpoint )
print (f" * {Engine_midpoint:.3f} m is the midpoint of the component")

Lower_tank_height = float(input("Enter the height of the lower tank component starting from the bottom at 0 m (metres) all previous heights are included in this measurement : "))
Lower_tank_mass = float(input("Enter the mass of the lower tank component in kg (kilograms) : "))
Lower_tank_distance =float( Lower_tank_height + Engine_height )
Lower_tank_midpoint =float( Lower_tank_distance / 2 )
Lower_tank_moment = float( Lower_tank_mass * Lower_tank_midpoint )
print (f" * {Lower_tank_midpoint:.3f} m is the midpoint of the component")

Upper_tank_height = float(input("Enter the height of the upper tank component starting from the bottom at 0 m (metres) all previous heights are included in this measurement : "))
Upper_tank_mass = float(input("Enter the mass of the upper tank component in kg (kilograms) : "))
Upper_tank_distance =float( Upper_tank_height + Lower_tank_height )
Upper_tank_midpoint =float( Upper_tank_distance / 2 )
Upper_tank_moment = float( Upper_tank_mass * Upper_tank_midpoint )
print (f" * {Upper_tank_midpoint:.3f} m is the midpoint of the component")

Avioinics_height = float(input("Enter the height of the avionics component starting from the bottom at 0 m (metres) all previous heights are included in this measurement : "))
Avionics_mass = float(input("Enter the mass of the avionics component in kg (kilograms) : "))
Avionics_distance =float( Avioinics_height + Upper_tank_height )
Avionics_midpoint =float( Avionics_distance / 2 )
Avionics_moment = float( Avionics_mass * Avionics_midpoint )
print (f" * {Avionics_midpoint:.3f} m is the midpoint of the component")

Payload_height = float(input("Enter the height of the payload component starting from the bottom at 0 m (metres) all previous heights are included in this measurement : "))
Payload_mass = float(input("Enter the mass of the payload component in kg (kilograms) : "))
Payload_distance =float( Payload_height + Avioinics_height )
Payload_midpoint =float( Payload_distance / 2 )
Payload_moment = float( Payload_mass * Payload_midpoint )
print (f" * {Payload_midpoint:.3f} m is the midpoint of the component")

Nose_height = float(input("Enter the height of the nose cone component starting from the bottom at 0 m (metres) all previous heights are included in this measurement : "))
Nose_mass = float(input("Enter the mass of the nose cone component in kg (kilograms) : "))
Nose_distance =float( Nose_height + Payload_height )
Nose_midpoint =float( Nose_distance / 2 )
Nose_moment = float( Nose_mass * Nose_midpoint )
print (f" * {Nose_midpoint:.3f} m is the midpoint of the component")

Total_height = float( Nose_height )
print(f" * {Total_height} m is the total height.")

M = float( Total_height / 2 )
Q = float( Total_height / 4 )
Half_of_quarter = float( Q / 2 )
UPM = float( M + Half_of_quarter )
LPM = float( M - Half_of_quarter )
Total_mass = float( Fins_mass + Engine_mass + Lower_tank_mass + Upper_tank_mass + Avionics_mass + Payload_mass + Nose_mass )
print(f" * {Total_mass} kg is the total mass.")


Cg_moment_sum = float( Fins_moment + Engine_moment + Lower_tank_moment + Upper_tank_moment + Avionics_moment + Payload_moment + Nose_moment )
Cg = float(  Cg_moment_sum / Total_mass )
print(f" * The Cg (centre of gravity) is approximately {Cg:.3f} m (metres) high in the rocket from the bottom to the top, this will then be used to determine stability on the basis of the cg.")

if Cg >= UPM and Cg < Total_height :
    print(" * The rocket is predicted to be optimally stable during flight which is solely based on the vertical position of the cg.")
elif Cg > M and Cg <= UPM :
    print(" * The rocket is predicted to be marginally stable during flight which is solely based on the vertical position of the cg.")
elif Cg == M :
    print(" * The rocket is predicted to be neutrally stable during flight which is solely based on the vertical position of the cg.")
elif M > Cg and Cg > LPM :
    print(" * The rocket is predicted to be marginally unstable during flight  which is solely based on the vertical position of the cg.")
elif Cg <= LPM :
    print(" * The rocket is predicted to be substantially unstable during flight which is solely based on the vertical position of the cg.")
                    
Cylinder_height = Payload_height
Singular_nose_height = Total_height - Payload_height
print(f" * {Singular_nose_height} m is the height for the nose component alone.")
Radius = Body_diameter / 2
print(f" * {Radius} is the radius")
Exposed_cylinder_area = 2 * math.pi  * Radius * Cylinder_height + math.pi * Radius ** 2
print( f" * {Exposed_cylinder_area:.3f} m² is the surface area of the exposed cyinder excluding the surface of the top circle as its covered and not exposed. " )


if Nose_type == "Conical" :
    Slant_degree = float(input("Enter the degree of the cone in regard to an imaginary vertical axis touching the cones edge and is perpendicular to the base circular surface (Degrees °) : "))
    print(f" * {Slant_degree} is the degree of the of the slant of the cone relative to the imaginary vertical axis and perpendicular to the base surface.")
    Slant_degree = math.radians(Slant_degree)
    Slant_height = Radius / math.sin( Slant_degree)
    print(f" * {Slant_height:.3f} m is the height of the slant of the cone.")
    Nose_surface_area = math.pi * Radius * Slant_height
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the conical nose excluding the circular bottom thats not exposed.")
    Total_surface_area = Exposed_cylinder_area + Nose_surface_area
    print(f" * {Total_surface_area:.3f} m² is the total surface area of the rocket.")

elif Nose_type == "Hemispherical" :
    Nose_surface_area = 2 * math.pi * Radius ** 2
    Unused_height = Singular_nose_height - Radius
    print(f" * {Unused_height} this is the unused height" )
    New_total_height = Total_height - Unused_height
    print(f" * {New_total_height} this is the new  height" )
    Total_height = New_total_height
    print(f" * Since there was a change in height due to the height of the nose component differeing from the first input entered due to the hemisphere relying on body radius the new height will be {Total_height:.3f} m")
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the hemispherical nose excluding the circular bottom thats not exposed.")
    Total_surface_area = Exposed_cylinder_area + Nose_surface_area
    print(f" * {Total_surface_area:.3f} m² is the total surface area of the rocket.")

elif Nose_type == "Long eliptical" :
    Nose_surface_area_1 = ((math.pi * Radius )* (Singular_nose_height ** 2)) /  (math.sqrt ( (Singular_nose_height ** 2) - (Radius ** 2)))
    Nose_surface_area_2 =  math.asin(math.sqrt(( Singular_nose_height ** 2)-( Radius ** 2))/(Singular_nose_height))
    Nose_surface_area = Nose_surface_area_1 * Nose_surface_area_2
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the Long eliptical nose excluding the circular bottom thats not exposed.")
    Total_surface_area = Exposed_cylinder_area + Nose_surface_area
    print(f" * {Total_surface_area:.3f} m² is the total surface area of the rocket.")

elif Nose_type == "Parabolic":
    Nose_surface_area_1 = (math.pi*(Radius))/(6 *( Singular_nose_height ** 2 ))
    Nose_surface_area_2 = ((( Radius ** 2 ) + (4 * ( Singular_nose_height ** 2)))**1.5 - (Radius ** 3))
    Nose_surface_area = Nose_surface_area_1 * Nose_surface_area_2
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the  parabolic nose excluding the circular bottom thats not exposed.")
    Total_surface_area = Exposed_cylinder_area + Nose_surface_area
    print(f" * {Total_surface_area:.3f} m² is the total surface area of the rocket.")

elif Nose_type == "Tangent ogive":
    R = (( Radius ** 2) + ( Singular_nose_height ** 2 ))/(2 * Radius)
    print (f" * {R} is the R")
    Nose_surface_area_1 = 2 * math.pi * R
    Nose_surface_area_2 =  (Singular_nose_height - ( R - Radius) * (math.asin  ( Singular_nose_height/R)))
    Nose_surface_area = Nose_surface_area_1 * Nose_surface_area_2
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the Tangent ogive nose excluding the circular bottom thats not exposed.")
    Total_surface_area = Exposed_cylinder_area + Nose_surface_area
    print(f" * {Total_surface_area:.3f} m² is the total surface area of the rocket.")

elif Nose_type == "Haack series":
    Prefactor = 2 * ( math.sqrt(math.pi)) * Radius
    def f ( x ) :
        return (math.sin(x)) * (math.sqrt((( Singular_nose_height ** 2)/(4) * ((x) - (math.sin(2 * x)/(2))) + ((Radius ** 2)) * (  (math.sin (x))** 2/(math.pi)))))
    Integral_result , error = quad( f , 0,  math.pi)
    Nose_surface_area = Prefactor * Integral_result
    print(f" * {Nose_surface_area:.3f} is the surface area of the haack series nose .")
    Total_surface_area = Exposed_cylinder_area + Nose_surface_area
    print(f" * {Total_surface_area:.3f} m² is the total surface area of the rocket.")
    

    
   
    



        
