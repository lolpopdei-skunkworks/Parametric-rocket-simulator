import math
from scipy.integrate import quad

# V2 test values

# Enter the Fin geometry shape for the rocket it could be either (Rectangular) , (Swept) , (Tapered swept) , (Delta) , (Clipped delta) , (Trapezoidal) exactly paste in one of these fin types without parentheses : Tapered swept
# * Tapered swept fins are being used for the rocket:
# Enter the number of fins present on the rocket it should be in the range of 2-5 fins : 4
# Enter the overall height of one tapered swept fin (m) : 4.401
# Enter the measurement of the root chord of a single tapered swept fin in (m) : 4.00
# Enter the measurement of the tip chord of a single tapered swept fin in (m) , the tip chord has to be less than the root chord and the overall height : 1.720
# Enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m) ultimately the semi-span : 0.9565
# Enter the thickness of the swept fin in (mm) : 120
# * The total exposed surface area ( * excluding the root rectangle as it connects the fin to the rocket boady isn't exposed) of all 4 fins is 24.574 m²
# Enter the individual mass (kg) of one fin : 135
# * The total mass of all 4 fins is 540.0 kg
# Enter the diameter of the main body of the rocket (m) : 1.651
# Enter the length of a singular engine component starting from at 0 m (metres) : 2.165
# Enter the mass of the engine component in kg (kilograms) : 1076
# * 1.083 m is the midpoint of the component
# Enter the length of a singular lower tank component starting from 0 m (metres) : 2.700
# Enter the mass of the lower tank component in kg (kilograms) : 5420
# * 3.515 m is the midpoint of the component
# Enter the length of a singular upper tank component starting from 0 m (metres) : 2.700
# Enter the mass of the upper tank component in kg (kilograms) : 4190
# * 6.215 m is the midpoint of the component
# Enter the length of a singular avionics component starting from 0 m (metres) : 0.900
# Enter the mass of the avionics component in kg (kilograms) : 294
# * 8.015 m is the midpoint of the component
# Enter the length of a singular payload component starting from 0 m (metres) : 1.160
# Enter the mass of the payload component in kg (kilograms) : 975
# * 9.045 m is the midpoint of the component
# * 49.923 m² is the surface area of the exposed cyinder excluding the surface of the top circle as its covered and not exposed also the cone area is also excluded here because it is solely the area of the cylindrical body. 
# Enter the nose geometry shape for the rocket it could be either (Conical) , (Hemispherical) , (Long elliptical) , (Parabolic) , (Tangent ogive) , (Haack series) exactly paste in one of these cone types without parentheses : Tangent ogive
# * Tangent ogive nose is being used for the rocket:
# Enter the length of a singular nose component starting from 0 m (metres) : 4.411
# Enter the mass of the nose cone component in kg (kilograms) : 282
# * 11.831 m is the midpoint of the component
# * 12.198 is the R
# * 15.570 m² is the surface area of the Tangent ogive nose excluding the circular bottom thats not exposed.
# Enter the fins vertical position (m) , where it is measured from the bottom of the rockets body 0 m to the top of the fins root chord. The vertical position cannot be lower than 4.0 m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than 9.625 m : 4.411
# * 2.503 m is the midpoint of all the fins component
# * Nose CP is 2.035 m from the tip (12.001 m from the bottom).
# * 90.068 m² is the total surface area of the rocket thats exposed including the fins , nose and body.
# * 12777.000 kg is the total mass of the entire rocket with every mass of each component combined.
# * The Cp (centre of pressure) is approximately 4.691 m (metres) high in the rocket from the bottom to the top.
# * The Cg (centre of gravity) is approximately 4.862 m (metres) high in the rocket from the bottom to the top.
# * The static margin of the rocket is approximately 0.104 calibers.
# * The rocket has a thin margin of neutral stability and tightly stable as the Cp (centre of pressure) lies slightly lower than the Cg (centre of gravity) in a bottom to nose tip configuration.
# * The new overall height of the rocket including the fin extrusions and after other changes is 14.036 m (metres) .
# * The fin tip to tip span of the rocket with 4 fins is 3.564 m (metres) .

# Fin selection first to build the rocket from bottom up
Fin_type = str(input(" Enter the Fin geometry shape for the rocket it could be either (Rectangular) , (Swept) , (Tapered swept) , (Delta) , (Clipped delta) , (Trapezoidal) exactly paste in one of these fin types without parentheses : "))

while Fin_type != "Rectangular" and Fin_type != "Swept" and Fin_type != "Tapered swept" and Fin_type != "Delta" and Fin_type != "Clipped delta" and Fin_type != "Trapezoidal" :
    Fin_type = str(input(" Unreasonable entry, enter the Fin geometry shape for the rocket it could be either (Rectangular) , (Swept) , (Tapered swept) , (Delta) , (Clipped delta) , (Trapezoidal) exactly paste in one of these fin types without parentheses : "))
if Fin_type == "Rectangular" :
    print(" * Rectangular fins are being used for the rocket:")
elif Fin_type == "Swept" :
    print(" * Swept fins are being used for the rocket:")
elif Fin_type == "Tapered swept" :
    print(" * Tapered swept fins are being used for the rocket:")
elif Fin_type == "Delta" :
    print(" * Delta fins are being used for the rocket:")
elif Fin_type == "Clipped delta" :
    print(" * Clipped delta fins are being used for the rocket:")
elif Fin_type == "Trapezoidal" :
    print(" * Trapezoidal fins are being used for the rocket:")

#################################################################################################################################################################################################################################################

if Fin_type == "Rectangular" :
    Number_of_fins = int(input("Enter the number of fins present on the rocket it should be in the range of 2-5 fins : "))
    while Number_of_fins < 2 or Number_of_fins > 5 :
        Number_of_fins = int(input("Invalid number of fins the rocket can have a range of 2 to 5 fins only , no more or no less : "))
    Root_chord = float(input("Enter the measurement of the rectangular fin based on how tall it would be , substantially the vertical height ( * The root chord and tip chord here they are the same because this a rectangular fin ) of a single rectangular fin in (m) : "))
    while Root_chord <= 0 :
        Root_chord = float(input("Invalid value, enter the measurement of the rectangular fin based on how tall it would be , substantially the vertical height ( * The root chord and tip chord here they are the same because this a rectangular fin ) of a single rectangular fin in (m) : "))
    Tip_chord = Root_chord
    Semi_span = float(input("Enter the measurement of the rectangular fin based on how far it spans from the rockets body , substantially the horizontal length of a single rectangular fin in (m) : "))
    while Semi_span <= 0 :
        Semi_span = float(input("Invalid value, enter the measurement of the rectangular fin based on how far it spans from the rockets body , substantially the horizontal length of a single rectangular fin in (m) : "))
    Fin_thickness = float(input("Enter the thickness of the rectangular fin in (mm) : "))
    while Fin_thickness <= 0:
        Fin_thickness = float(input("Invalid value, enter the thickness of the rectangular fin in (mm) : "))
    Fin_thickness = Fin_thickness/1000
    l = ( 2 * Semi_span) + Root_chord
    Surface_area_fin1 = l * Fin_thickness # Area of the rectangle in the middle of the fins
    Surface_area_fin2 = 2 * ( Root_chord * Semi_span ) # Area of the two rectangular broad faces
    Fin_surface_area = Surface_area_fin2 + Surface_area_fin1 # Summation of the area of the two rectangular broad faces and the area rectangle in the midde to find the individual surface area of one fin
    Fin_mass = float(input("Enter the individual mass (kg) of one fin : "))
    while Fin_mass <= 0 :
        Fin_mass = float(input("Invalid value, enter the individual mass (kg) of one fin : "))
    Fin_height = Root_chord
    Total_fins_surface_area = Fin_surface_area * Number_of_fins
    Total_Fins_mass = Number_of_fins * Fin_mass
    Fin_sweep = 0
        
################################################################################################################################################################################################################################################
    
elif Fin_type == "Swept" :
    Number_of_fins = int(input("Enter the number of fins present on the rocket it should be in the range of 2-5 fins : "))
    while Number_of_fins < 2 or Number_of_fins > 5 :
        Number_of_fins = int(input("Invalid number of fins the rocket can have a range of 2 to 5 fins only , no more or no less : "))
    Fin_height = float(input("Enter the overall height of one swept fin (m) : ")) # Height of an individual fin
    while Fin_height <= 0 :
        Fin_height = float(input("Invalid value, enter the overall height of one swept fin (m) : ")) # Height of an individual fin
    Root_chord = float(input("Enter the measurement of the root chord of a single swept fin in (m) since its a parallelogram with equal bases on both sides the tip chord will also be of the same measurement but it cant be greater than the overall fin height : "))
    while Fin_height < Root_chord or Root_chord <= 0 :
        Root_chord = float(input("Invalid root chord value (m) since its a parallelogram with equal bases on both sides the tip chord will also be of the same measurement but it cannot be greater than the overall fin height : "))
    Tip_chord = Root_chord # Because here both side
    Semi_span = float(input("Enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m), sunstantially the semi-span : "))
    while Semi_span <= 0 :
        Semi_span = float(input("Invalid value, enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m), sunstantially the semi-span : "))
    Fin_thickness = float(input("Enter the thickness of the swept fin in (mm) : "))
    while Fin_thickness <= 0 :
        Fin_thickness = float(input("Invalid value, enter the thickness of the swept fin in (mm) : "))
    Fin_thickness = Fin_thickness/1000
    i = Fin_height - Root_chord
    b = math.sqrt( ( i ** 2 ) + ( Semi_span **2 ) )
    l = ( 2 * b ) + Root_chord
    Surface_area_fin1 = l * Fin_thickness
    Surface_area_fin2 = 2 * ( (( Root_chord + Tip_chord ) * Semi_span ) / 2 )   # Assumes both root chord and tip chord stay flushed meaning they are parallel in the same plane
    Fin_surface_area = Surface_area_fin1 + Surface_area_fin2
    Sweep_length = Fin_height - Tip_chord
    Fin_mass = float(input("Enter the individual mass (kg) of one fin : "))
    while Fin_mass <= 0 :
        Fin_mass = float(input("Invalid value, enter the individual mass (kg) of one fin : "))
    Total_Fins_mass = Number_of_fins * Fin_mass
    print(f" * The total mass of all {Number_of_fins} fins is {Total_Fins_mass} kg")
    Total_fins_surface_area = Fin_surface_area * Number_of_fins
    print(f" * The total exposed surface area ( * excluding the root rectangle as it connects the fin to the rocket body isn't exposed) of all {Number_of_fins} fins is {Total_fins_surface_area:.3f} m²")
    Fin_sweep = Fin_height - Tip_chord # Assumes both root chord and tip chord stay flushed meaning they are parallel in the same plane

################################################################################################################################################################################################################################################
elif Fin_type == "Tapered swept" :
    Number_of_fins = int(input("Enter the number of fins present on the rocket it should be in the range of 2-5 fins : "))
    while Number_of_fins < 2 or Number_of_fins > 5 :
        Number_of_fins = int(input("Invalid number of fins the rocket can have a range of 2 to 5 fins only , no more or no less : "))
    Fin_height = float(input("Enter the overall height of one tapered swept fin (m) : ")) # Height of an individual fin
    while Fin_height <= 0 :
        Fin_height = float(input("Invalid value, enter the overall height of one swept fin (m) : ")) # Height of an individual fin
    Root_chord = float(input("Enter the measurement of the root chord of a single tapered swept fin in (m) : "))
    while Fin_height < Root_chord or Root_chord <= 0 :
        Root_chord = float(input("Invalid root chord value (m) since its an irregualr parallelogram the root chord will be less than the overall height : "))
    Tip_chord = float(input("Enter the measurement of the tip chord of a single tapered swept fin in (m) , the tip chord has to be less than the root chord and the overall height : "))
    while Tip_chord >= Root_chord or Tip_chord <= 0 :
        Tip_chord = float(input("Invalid this tip chord should be smaller than the root chord , enter the measurement again of the tip chord of a single tapered swept fin in (m) , the tip chord has to be less than the root chord : "))
    Semi_span = float(input("Enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m) ultimately the semi-span : "))
    while Semi_span <= 0 :
        Semi_span = float(input("Invalid value, enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m), sunstantially the semi-span : "))
    Fin_thickness = float(input("Enter the thickness of the swept fin in (mm) : "))
    while Fin_thickness <= 0 :
        Fin_thickness = float(input("Invalid value, enter the thickness of the swept fin in (mm) : "))
    Fin_thickness = Fin_thickness/1000
    i = Fin_height  - Root_chord
    Sweep_length = Fin_height - Tip_chord
    a = math.sqrt (( i ** 2 ) + ( Semi_span ** 2 ))  # Assumes both root chord and tip chord stay flushed meaning they are parallel in the same plane
    b = math.sqrt (( Sweep_length ** 2 ) + ( Semi_span ** 2 ))
    l = a + b + Tip_chord
    Surface_area_fin1 = l * Fin_thickness
    r = Fin_height * Semi_span
    t1 = ( i * Semi_span )/2
    t2 = ( Sweep_length * Semi_span )/2
    t3 = t1 + t2
    Surface_area_fin2 = 2 * ( r-t3 )
    Fin_surface_area = Surface_area_fin1 + Surface_area_fin2
    Total_fins_surface_area = Fin_surface_area * Number_of_fins
    print(f" * The total exposed surface area ( * excluding the root rectangle as it connects the fin to the rocket boady isn't exposed) of all {Number_of_fins} fins is {Total_fins_surface_area:.3f} m²")
    Fin_mass = float(input("Enter the individual mass (kg) of one fin : "))
    while Fin_mass <= 0 :
        Fin_mass = float(input("Invalid value, enter the individual mass (kg) of one fin : "))
    Total_Fins_mass = Number_of_fins * Fin_mass
    print(f" * The total mass of all {Number_of_fins} fins is {Total_Fins_mass} kg")
    Fin_sweep = Fin_height - Tip_chord # Assumes both root chord and tip chord stay flushed meaning they are parallel in the same plane
    
###############################################################################################################################################################################################################################################
elif Fin_type == "Delta" :
    Number_of_fins = int(input("Enter the number of fins present on the rocket it should be in the range of 2-5 fins : "))
    while Number_of_fins < 2 or Number_of_fins > 5 :
        Number_of_fins = int(input("Invalid number of fins the rocket can have a range of 2 to 5 fins only , no more or no less : "))
    Fin_height = float(input("Enter the overall height of one swept fin (m) this is also going to be the root chord of the delta fin where it is just a right angled triangle : ")) # Height of an individual fin
    while Fin_height <= 0 :
        Fin_height = float(input("Invalid value, enter the overall height of one swept fin (m) : ")) # Height of an individual fin
    Root_chord = Fin_height
    Semi_span = float(input("Enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m), sunstantially the semi-span : "))
    while Semi_span <= 0 :
        Semi_span = float(input("Invalid value, enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m), sunstantially the semi-span : "))
    Fin_thickness = float(input("Enter the thickness of the swept fin in (mm) : "))
    while Fin_thickness <= 0 :
        Fin_thickness = float(input("Invalid value, enter the thickness of the swept fin in (mm) : "))
    Fin_thickness = Fin_thickness/1000
    b = Semi_span
    a = math.sqrt (( Root_chord ** 2 ) + ( Semi_span ** 2 ))
    l = a + b
    Surface_area_fin1 = l * Fin_thickness
    Surface_area_fin2 = 2 * (( Semi_span * Root_chord ) / 2 )
    Fin_surface_area = Surface_area_fin1 + Surface_area_fin2
    Total_fins_surface_area = Fin_surface_area * Number_of_fins
    print(f" * The total exposed surface area ( * excluding the root rectangle as it connects the fin to the rocket body isn't exposed) of all {Number_of_fins} fins is {Total_fins_surface_area:.3f} m²")
    Fin_mass = float(input("Enter the individual mass (kg) of one fin : "))
    while Fin_mass <= 0 :
        Fin_mass = float(input("Invalid value, enter the individual mass (kg) of one fin : "))
    Total_Fins_mass = Number_of_fins * Fin_mass
    print(f" * The total mass of all {Number_of_fins} fins is {Total_Fins_mass} kg")
    Fin_sweep = Root_chord
 
################################################################################################################################################################################################################################################
elif Fin_type == "Clipped delta" :
    Number_of_fins = int(input("Enter the number of fins present on the rocket it should be in the range of 2-5 fins : "))
    while Number_of_fins < 2 or Number_of_fins > 5 :
        Number_of_fins = int(input("Invalid number of fins the rocket can have a range of 2 to 5 fins only , no more or no less : ")) 
    Fin_height = float(input("Enter the overall height of one swept fin (m) this is also going to be the root chord of the clipped delta fin where it is composed of a right angled triangle and a rectangle : ")) # Height of an individual fin
    while Fin_height <= 0 :
        Fin_height = float(input("Invalid value, enter the overall height of one swept fin (m) : ")) # Height of an individual fin
    Root_chord = Fin_height
    Tip_chord = float(input("Enter the measurement of the tip chord of a single clipped delta fin in (m) , the tip chord has to be less than the root chord : "))
    while Tip_chord >= Root_chord or Tip_chord <= 0 :
        Tip_chord = float(input("Invalid this tip chord should be smaller than the root chord , enter the measurement again of the tip chord of a single clipped delta fin in (m) , the tip chord has to be less than the root chord : "))
    Semi_span = float(input("Enter the measurement of the clipped delta fin based on how far it spans from the rockets body , substantially the horizontal length of a single clipped delta fin in (m), substantially the semi-span : "))
    while Semi_span <= 0 :
        Semi_span = float(input("Invalid value, enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m), sunstantially the semi-span : "))
    Fin_thickness = float(input("Enter the thickness of the clipped delta fin in (mm) : "))
    while Fin_thickness <= 0 :
        Fin_thickness = float(input("Invalid value, enter the thickness of the swept fin in (mm) : "))
    Fin_thickness = Fin_thickness/1000
    b = Semi_span
    a = math.sqrt (( Root_chord ** 2 ) + ( Semi_span ** 2 ))
    l = (a + b + Tip_chord)
    Triangle_length = (Root_chord - Tip_chord)
    composite_1 = (( Semi_span * Triangle_length ) / 2)
    composite_2 = (Tip_chord * Semi_span)
    Surface_area_fin1 = l * Fin_thickness
    Surface_area_fin2 = 2 * (composite_1 + composite_2)
    Fin_surface_area = Surface_area_fin1 + Surface_area_fin2
    Total_fins_surface_area = Fin_surface_area * Number_of_fins
    print(f" * The total exposed surface area ( * excluding the root rectangle as it connects the fin to the rocket body isn't exposed) of all {Number_of_fins} fins is {Total_fins_surface_area:.3f} m²")
    Fin_mass = float(input("Enter the individual mass (kg) of one fin : "))
    while Fin_mass <= 0 :
        Fin_mass = float(input("Invalid value, enter the individual mass (kg) of one fin : "))
    Total_Fins_mass = Number_of_fins * Fin_mass
    print(f" * The total mass of all {Number_of_fins} fins is {Total_Fins_mass} kg")
    Fin_sweep = Root_chord - Tip_chord # Assumes the tip chord being flushed with the root chord across the same plane
    
################################################################################################################################################################################################################################################
elif Fin_type == "Trapezoidal" :
    Number_of_fins = int(input("Enter the number of fins present on the rocket it should be in the range of 2-5 fins : "))
    while Number_of_fins < 2 or Number_of_fins > 5 :
        Number_of_fins = int(input("Invalid number of fins the rocket can have a range of 2 to 5 fins only , no more or no less : "))
    Fin_height = float(input("Enter the overall height of one trapezoidal fin (m) this is also going to be the root chord of the trapezoidal fin : ")) # Height of an individual fin
    while Fin_height <= 0 :
        Fin_height = float(input("Invalid value, enter the overall height of one swept fin (m) : ")) # Height of an individual fin
    Root_chord = Fin_height
    Tip_chord = float(input("Enter the measurement of the tip chord of a single trapezoidal fin in (m) , the tip chord has to be less than the root chord : "))
    while Tip_chord >= Root_chord or Tip_chord <= 0 :
        Tip_chord = float(input("Invalid this tip chord should be smaller than the root chord , enter the measurement again of the tip chord of a single trapezoidal fin in (m) , the tip chord has to be less than the root chord : "))
    Semi_span = float(input("Enter the measurement of the trapezoidal fin based on how far it spans from the rockets body , substantially the horizontal length of a single trapezoidal fin in (m), substantially the semi-span : "))
    while Semi_span <= 0 :
        Semi_span = float(input("Invalid value, enter the measurement of the swept fin based on how far it spans from the rockets body , substantially the horizontal length of a single swept fin in (m), sunstantially the semi-span : "))
    Fin_thickness = float(input("Enter the thickness of the trapezoidal fin in (mm) : "))
    while Fin_thickness <= 0 :
        Fin_thickness = float(input("Invalid value, enter the thickness of the swept fin in (mm) : "))
    Fin_thickness = Fin_thickness/1000
    h = Semi_span
    a = Tip_chord
    b = Root_chord
    Base_1 = ( Root_chord - Tip_chord )/2
    Base_2 = Base_1
    Hypotenuse_1 = math.sqrt(( Base_1 ** 2 ) + ( h ** 2 ))
    Hypotenuse_2 = Hypotenuse_1
    l = Hypotenuse_1 + Hypotenuse_2 + Tip_chord
    Surface_area_fin1 = l * Fin_thickness
    Surface_area_fin2 = 2 * ((( a + b ) * h ) / 2 )
    Fin_surface_area = Surface_area_fin1 + Surface_area_fin2
    Total_fins_surface_area = Fin_surface_area * Number_of_fins
    print(f" * The total exposed surface area ( * excluding the root rectangle as it connects the fin to the rocket body isn't exposed) of all {Number_of_fins} fins is {Total_fins_surface_area:.3f} m²")
    Fin_mass = float(input("Enter the individual mass (kg) of one fin : "))
    while Fin_mass <= 0 :
        Fin_mass = float(input("Invalid value, enter the individual mass (kg) of one fin : "))
    Total_Fins_mass = Number_of_fins * Fin_mass
    print(f" * The total mass of all {Number_of_fins} fins is {Total_Fins_mass} kg")
    Fin_sweep = (Fin_height - Tip_chord) / 2

################################################################################################################################################################################################################################################

Body_diameter = float(input("Enter the diameter of the main body of the rocket (m) : "))
while Body_diameter <= 0 :
    Body_diameter = float(input("Invalid value, enter the diameter of the main body of the rocket (m) : "))
    
Engine_length = float(input(f"Enter the length of a singular engine component starting from at 0 m (metres) : "))
while Engine_length <= 0 :
    Engine_length = float(input(f"Invalid length enter a height that is bigger than 0 m (metres) : " ))
Engine_top_position = Engine_length
Engine_mass = float(input("Enter the mass of the engine component in kg (kilograms) : "))
while Engine_mass <= 0 :
    Engine_mass = float(input("Invalid value, enter the mass of the engine component in kg (kilograms) : "))
Engine_top_position=float( Engine_length + 0 )
Engine_midpoint =float( Engine_top_position / 2 )
Engine_moment = float( Engine_mass * Engine_midpoint )
print (f" * {Engine_midpoint:.3f} m is the midpoint of the component")
    
Lower_tank_length = float(input("Enter the length of a singular lower tank component starting from 0 m (metres) : "))
while Lower_tank_length <= 0 :
    Lower_tank_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
Lower_tank_mass = float(input("Enter the mass of the lower tank component in kg (kilograms) : "))
while Lower_tank_mass <= 0 :
    Lower_tank_mass = float(input("Invalid value, enter the mass of the lower tank component in kg (kilograms) : "))
Lower_tank_top_position = float( Lower_tank_length + Engine_top_position )
Lower_tank_midpoint = float( (Lower_tank_length / 2) + Engine_top_position )
Lower_tank_moment = float( Lower_tank_mass * Lower_tank_midpoint )
print (f" * {Lower_tank_midpoint:.3f} m is the midpoint of the component")

Upper_tank_length = float(input("Enter the length of a singular upper tank component starting from 0 m (metres) : "))
while Upper_tank_length <= 0 :
    Upper_tank_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
Upper_tank_mass = float(input("Enter the mass of the upper tank component in kg (kilograms) : "))
while Upper_tank_mass <= 0 :
    Upper_tank_mass = float(input("Invalid value, enter the mass of the upper tank component in kg (kilograms) : "))
Upper_tank_top_position = float( Upper_tank_length + Lower_tank_top_position )
Upper_tank_midpoint = float( (Upper_tank_length / 2) + Lower_tank_top_position )
Upper_tank_moment = float( Upper_tank_mass * Upper_tank_midpoint )
print (f" * {Upper_tank_midpoint:.3f} m is the midpoint of the component")

Avionics_length = float(input("Enter the length of a singular avionics component starting from 0 m (metres) : "))
while Avionics_length <= 0 :
    Avionics_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
Avionics_mass = float(input("Enter the mass of the avionics component in kg (kilograms) : "))
while Avionics_mass <= 0 :
    Avionics_mass = float(input("Invalid value, enter the mass of the avionics component in kg (kilograms) : "))
Avionics_top_position = float( Avionics_length + Upper_tank_top_position )
Avionics_midpoint = float( (Avionics_length / 2) + Upper_tank_top_position )
Avionics_moment = float( Avionics_mass * Avionics_midpoint )
print (f" * {Avionics_midpoint:.3f} m is the midpoint of the component")    

Payload_length = float(input("Enter the length of a singular payload component starting from 0 m (metres) : "))
while Payload_length <= 0 :
    Payload_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
Payload_mass = float(input("Enter the mass of the payload component in kg (kilograms) : "))
while Payload_mass <= 0 :
    Payload_mass = float(input("Invalid value,enter the mass of the payload component in kg (kilograms) : "))
Payload_top_position = float( Payload_length + Avionics_top_position )
Payload_midpoint = float( (Payload_length / 2) + Avionics_top_position )
Payload_moment = float( Payload_mass * Payload_midpoint )
print (f" * {Payload_midpoint:.3f} m is the midpoint of the component")

Cylinder_height = Payload_top_position
Radius = Body_diameter / 2

Exposed_cylinder_area = 2 * math.pi  * Radius * Cylinder_height
print( f" * {Exposed_cylinder_area:.3f} m² is the surface area of the exposed cyinder excluding the surface of the top circle as its covered and not exposed also the cone area is also excluded here because it is solely the area of the cylindrical body. " ) 

#################################################################################################################################################################################################################################################


Nose_type = str(input(" Enter the nose geometry shape for the rocket it could be either (Conical) , (Hemispherical) , (Long elliptical) , (Parabolic) , (Tangent ogive) , (Haack series) exactly paste in one of these cone types without parentheses : "))

while Nose_type != "Conical" and Nose_type != "Hemispherical" and Nose_type != "Long elliptical" and Nose_type != "Parabolic" and Nose_type != "Tangent ogive" and Nose_type != "Haack series" :
    Nose_type = str(input(" Unreasonable entry, enter the nose geometry shape for the rocket it could be either (Conical) , (Hemispherical) , (Long elliptical) , (Parabolic) , (Tangent ogive) , (Haack series) exactly paste in one of these cone types without parentheses : "))

if Nose_type == "Conical" :
    print(" * Conical nose is being used for the rocket:")
elif Nose_type == "Hemispherical" :
    print(" * Hemispherical nose is being used for the rocket:")
elif Nose_type == "Long elliptical" :
    print(" * Long elliptical nose is being used for the rocket:")
elif Nose_type == "Parabolic" :
    print(" * Parabolic nose is being used for the rocket:")
elif Nose_type == "Tangent ogive" :
    print(" * Tangent ogive nose is being used for the rocket:")
elif Nose_type == "Haack series" :
    print(" * Haack series nose is being used for the rocket:")

if Nose_type == "Hemispherical" : # Exclusion of a term is deliberate to eliminate hiddern surface area
    Nose_surface_area = 2 * math.pi * Radius ** 2
    Nose_length = float(Radius)
    Total_height = Cylinder_height + Nose_length
    print (f" * {Total_height:.3f} m is the height of the rocket excluding fin extrusions:")
    Nose_top_position = Total_height
    Nose_midpoint = float( (Nose_length / 2) + Payload_top_position )
    Nose_mass = float(input("Enter the mass of the nose cone component in kg (kilograms) : "))
    while Nose_mass <= 0 :
        Nose_mass = float(input("Invalid value, enter the mass of the nose cone component in kg (kilograms) : "))
    Nose_moment = float( Nose_mass * Nose_midpoint )
        
elif Nose_type == "Conical" :
    Nose_length = float(input("Enter the length of a singular nose component starting from 0 m (metres) : "))
    while Nose_length <= 0 :
        Nose_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
    Nose_mass = float(input("Enter the mass of the nose cone component in kg (kilograms) : "))
    while Nose_mass <= 0 :
        Nose_mass = float(input("Invalid value, enter the mass of the nose cone component in kg (kilograms) : "))
    Nose_top_position = float( Nose_length + Payload_top_position )
    Total_height = Nose_top_position
    Nose_midpoint = float( (Nose_length / 2) + Payload_top_position )
    Nose_moment = float( Nose_mass * Nose_midpoint )
    print (f" * {Nose_midpoint:.3f} m is the midpoint of the component")
    Slant_degree = float(input("Enter the degree of the cone in regard to an imaginary vertical axis touching the cones edge and is perpendicular to the base circular surface (Degrees °) : "))
    while Slant_degree <= 0 or Slant_degree >= 180 :
        Slant_degree = float(input("Invalid value, enter the degree of the cone in regard to an imaginary vertical axis touching the cones edge and is perpendicular to the base circular surface (Degrees °) : "))
    print(f" * {Slant_degree} is the degree of the of the slant of the cone relative to the imaginary vertical axis and perpendicular to the base surface.")
    Slant_degree = math.radians(Slant_degree)
    Slant_height = Radius / math.sin( Slant_degree)
    print(f" * {Slant_height:.3f} m is the height of the slant of the cone.")
    Nose_surface_area = math.pi * Radius * Slant_height
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the conical nose excluding the circular bottom thats not exposed.")

elif Nose_type == "Long elliptical" : # Exclusion of a term is deliberate to eliminate hiddern surface area
    Nose_length = float(input("Enter the length of a singular nose component starting from 0 m (metres) : "))
    while Nose_length <= 0 or Nose_length <= Radius :
        Nose_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
    Nose_mass = float(input("Enter the mass of the nose cone component in kg (kilograms) : "))
    while Nose_mass <= 0 :
        Nose_mass = float(input("Invalid value, enter the mass of the nose cone component in kg (kilograms) : "))
    Nose_top_position = float( Nose_length + Payload_top_position )
    Total_height = Nose_top_position
    Nose_midpoint = float( (Nose_length / 2) + Payload_top_position )
    Nose_moment = float( Nose_mass * Nose_midpoint )
    print (f" * {Nose_midpoint:.3f} m is the midpoint of the component")
    Nose_surface_area_1 = ((math.pi * Radius )* (Nose_length ** 2)) /  (math.sqrt ( (Nose_length ** 2) - (Radius ** 2)))
    Nose_surface_area_2 =  math.asin(math.sqrt(( Nose_length ** 2)-( Radius ** 2))/(Nose_length))
    Nose_surface_area = Nose_surface_area_1 * Nose_surface_area_2
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the Long eliptical nose excluding the circular bottom thats not exposed.")

elif Nose_type == "Parabolic": # Exclusion of a term is deliberate to eliminate hiddern surface area
    Nose_length = float(input("Enter the length of a singular nose component starting from 0 m (metres) : "))
    while Nose_length <= 0 :
        Nose_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
    Nose_mass = float(input("Enter the mass of the nose cone component in kg (kilograms) : "))
    while Nose_mass <= 0 :
        Nose_mass = float(input("Invalid value, enter the mass of the nose cone component in kg (kilograms) : "))
    Nose_top_position = float( Nose_length + Payload_top_position )
    Total_height = Nose_top_position
    Nose_midpoint = float( (Nose_length / 2) + Payload_top_position )
    Nose_moment = float( Nose_mass * Nose_midpoint )
    print (f" * {Nose_midpoint:.3f} m is the midpoint of the component")
    Nose_surface_area_1 = (math.pi*(Radius))/(6 *( Nose_length ** 2 ))
    Nose_surface_area_2 = ((( Radius ** 2 ) + (4 * ( Nose_length ** 2)))**1.5 - (Radius ** 3))
    Nose_surface_area = Nose_surface_area_1 * Nose_surface_area_2
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the  parabolic nose excluding the circular bottom thats not exposed.")

elif Nose_type == "Tangent ogive": # Exclusion of a term is deliberate to eliminate hiddern surface area
    Nose_length = float(input("Enter the length of a singular nose component starting from 0 m (metres) : "))
    while Nose_length <= 0 :
        Nose_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
    Nose_mass = float(input("Enter the mass of the nose cone component in kg (kilograms) : "))
    while Nose_mass <= 0 :
        Nose_mass = float(input("Invalid value, enter the mass of the nose cone component in kg (kilograms) : "))
    Nose_top_position = float( Nose_length + Payload_top_position )
    Total_height = Nose_top_position
    Nose_midpoint = float( (Nose_length / 2) + Payload_top_position )
    Nose_moment = float( Nose_mass * Nose_midpoint )
    print (f" * {Nose_midpoint:.3f} m is the midpoint of the component")
    R = (( Radius ** 2) + ( Nose_length ** 2 ))/(2 * Radius)
    print (f" * {R:.3f} is the R")
    Nose_surface_area_1 = 2 * math.pi * R
    Nose_surface_area_2 =  (Nose_length - ( R - Radius) * (math.asin( Nose_length/R)))
    Nose_surface_area = Nose_surface_area_1 * Nose_surface_area_2
    print(f" * {Nose_surface_area:.3f} m² is the surface area of the Tangent ogive nose excluding the circular bottom thats not exposed.")

elif Nose_type == "Haack series": # Exclusion of a term is deliberate to eliminate hiddern surface area also Von karman = 0
    Nose_length = float(input("Enter the length of a singular nose component starting from 0 m (metres) : "))
    while Nose_length <= 0 :
        Nose_length = float(input(f"Invalid length enter a measurement that is bigger than 0 m (metres) : " ))
    Nose_mass = float(input("Enter the mass of the nose cone component in kg (kilograms) : "))
    while Nose_mass <= 0 :
        Nose_mass = float(input("Invalid value, enter the mass of the nose cone component in kg (kilograms) : "))
    Nose_top_position = float( Nose_length + Payload_top_position )
    Total_height = Nose_top_position
    Nose_midpoint = float( (Nose_length / 2) + Payload_top_position )
    Nose_moment = float( Nose_mass * Nose_midpoint )
    print (f" * {Nose_midpoint:.3f} m is the midpoint of the component")
    Prefactor = 2 * ( math.sqrt(math.pi)) * Radius
    def f ( x ) :
        return (math.sin(x)) * (math.sqrt((( Nose_length ** 2)/(4) * ((x) - (math.sin(2 * x)/(2))) + ((Radius ** 2)) * (  (math.sin (x))** 2/(math.pi)))))
    Integral_result , error = quad( f , 0,  math.pi)
    Nose_surface_area = Prefactor * Integral_result
    print(f" * {Nose_surface_area:.3f} is the surface area of the haack series nose excluding the circular bottom thats not exposed.")
    
#################################################################################################################################################################################################################################################

if Fin_type == "Rectangular" :
    Fin_top_position = float(input(f"Enter the fins vertical position (m) , where it is measured from the bottom of the rockets body 0 m to the top of the fins root chord. The vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height} : "))
    while ( Fin_top_position < Root_chord or Fin_top_position > Cylinder_height ) :
            Fin_top_position = float(input(f"Invalid height the vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height} : "))
    print(f" * The total mass of all {Number_of_fins} fins is {Total_Fins_mass} kg")
    print(f" * The total exposed surface area ( * excluding the root rectangle as it connects the fin to the rocket body isn't exposed) of all {Number_of_fins} fins is {Total_fins_surface_area} m²")
    Fins_distance = float( Fin_top_position + 0 )
    Fins_midpoint = float(Fin_top_position-(Fin_height / 2))
    Fins_moment = float( Total_Fins_mass * Fins_midpoint )
    print (f" * {Fins_midpoint:.3f} m is the midpoint of the component")

elif Fin_type == "Swept" :
    Fin_top_position = float(input(f"Enter the fins vertical position (m) , where it is measured from the bottom of the rockets body 0 m to the top of the fins root chord. The vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height} m : "))
    while ( Fin_top_position < Root_chord or Fin_top_position > Cylinder_height ) :
        Fin_top_position = float(input(f"Invalid height the vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height} : "))
    if Fin_top_position < Fin_height :
        Dynamic_extrusion = Fin_height - Fin_top_position # New 0 m datum is the fin's lowest tip; body stages shift up by Dynamic_extrusion, 
        Total_height = Total_height + Dynamic_extrusion # and Fins_midpoint is the fin's centroid height above that same 0 m baseline.
        print(f" * Since the swept fins geometrically extend past the engine component 0 m , the new adjusted height for the entire rocket including the swept fins that extend beyond the engine component is {Total_height}")
        Fins_midpoint =float(( Fin_height / 3 ) * ((Root_chord + ( 2 * Tip_chord ))/( Root_chord + Tip_chord)))
        Fins_moment = float( Total_Fins_mass * Fins_midpoint )
        print (f" * {Fins_midpoint:.3f} m is the midpoint of all the fins component")    
        #
        Engine_top_position = float( Engine_length + Dynamic_extrusion )
        Engine_midpoint =float( Engine_top_position / 2 )
        Engine_moment = float( Engine_mass * Engine_midpoint )
        
        Lower_tank_top_position = float( Lower_tank_length + Engine_top_position )
        Lower_tank_midpoint = float( (Lower_tank_length / 2) + Engine_top_position )
        Lower_tank_moment = float( Lower_tank_mass * Lower_tank_midpoint )
        
        Upper_tank_top_position = float( Upper_tank_length + Lower_tank_top_position )
        Upper_tank_midpoint = float( (Upper_tank_length / 2) + Lower_tank_top_position )
        Upper_tank_moment = float( Upper_tank_mass * Upper_tank_midpoint )

        Avionics_top_position = float( Avionics_length + Upper_tank_top_position )
        Avionics_midpoint = float( (Avionics_length / 2) + Upper_tank_top_position )
        Avionics_moment = float( Avionics_mass * Avionics_midpoint )

        Payload_top_position = float( Payload_length + Avionics_top_position )
        Payload_midpoint = float( (Payload_length / 2) + Avionics_top_position )
        Payload_moment = float( Payload_mass * Payload_midpoint )

        Nose_top_position = float( Nose_length + Payload_top_position )
        Nose_midpoint = float( (Nose_length / 2) + Payload_top_position )
        Nose_moment = float( Nose_mass * Nose_midpoint )
        # Cylinder height will not be shifted because the fins are cylinders under the engine
    elif Fin_top_position >= Fin_height :
         Fins_midpoint = float ( Fin_top_position - (( Fin_height / 3 ) * ((Root_chord + ( 2 * Tip_chord ))/( Root_chord + Tip_chord))))
         Fins_moment = float( Total_Fins_mass * Fins_midpoint )
         print (f" * {Fins_midpoint:.3f} m is the midpoint of all the fins component")

elif Fin_type == "Tapered swept" :
    Fin_top_position = float(input(f"Enter the fins vertical position (m) , where it is measured from the bottom of the rockets body 0 m to the top of the fins root chord. The vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height} m : "))
    while ( Fin_top_position < Root_chord or Fin_top_position > Cylinder_height ) :
        Fin_top_position = float(input(f"Invalid height the vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height} : "))
    if Fin_top_position < Fin_height :
        Dynamic_extrusion = Fin_height - Fin_top_position # New 0 m datum is the fin's lowest tip; body stages shift up by Dynamic_extrusion, 
        Total_height = Total_height + Dynamic_extrusion  # and Fins_midpoint is the fin's centroid height above that same 0 m baseline.
        print(f" * Since the swept fins geometrically extend past the engine component 0 m , the new adjusted height for the entire rocket including the swept fins that extend beyond the engine component is {Total_height}")
        Fins_midpoint =float(( Fin_height / 3 ) * ((Root_chord + ( 2 * Tip_chord ))/( Root_chord + Tip_chord)))
        Fins_moment = float( Total_Fins_mass * Fins_midpoint )
        print (f" * {Fins_midpoint:.3f} m is the midpoint of all the fins component")    
        #       
        Engine_top_position = float( Engine_length + Dynamic_extrusion  )
        Engine_midpoint =float( Engine_top_position / 2 )
        Engine_moment = float( Engine_mass * Engine_midpoint )
        
        Lower_tank_top_position = float( Lower_tank_length + Engine_top_position )
        Lower_tank_midpoint = float( (Lower_tank_length / 2) + Engine_top_position )
        Lower_tank_moment = float( Lower_tank_mass * Lower_tank_midpoint )
        
        Upper_tank_top_position = float( Upper_tank_length + Lower_tank_top_position )
        Upper_tank_midpoint = float( (Upper_tank_length / 2) + Lower_tank_top_position )
        Upper_tank_moment = float( Upper_tank_mass * Upper_tank_midpoint )

        Avionics_top_position = float( Avionics_length + Upper_tank_top_position )
        Avionics_midpoint = float( (Avionics_length / 2) + Upper_tank_top_position )
        Avionics_moment = float( Avionics_mass * Avionics_midpoint )

        Payload_top_position = float( Payload_length + Avionics_top_position )
        Payload_midpoint = float( (Payload_length / 2) + Avionics_top_position )
        Payload_moment = float( Payload_mass * Payload_midpoint )

        Nose_top_position = float( Nose_length + Payload_top_position )
        Nose_midpoint = float( (Nose_length / 2) + Payload_top_position )
        Nose_moment = float( Nose_mass * Nose_midpoint )
        # Cylinder height will not be shifted because the fins are cylinders under the engine
    elif Fin_top_position >= Fin_height : 
         Fins_midpoint = float ( Fin_top_position - (( Fin_height / 3 ) * ((Root_chord + ( 2 * Tip_chord ))/( Root_chord + Tip_chord)))) 
         Fins_moment = float( Total_Fins_mass * Fins_midpoint )
         print (f" * {Fins_midpoint:.3f} m is the midpoint of all the fins component")

elif Fin_type == "Delta" :
    Fin_top_position = float(input(f"Enter the fins vertical position (m) , where it is measured from the bottom of the rockets body 0 m to the top of the fins root chord. The vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height:.3f} : "))
    while ( Fin_top_position < Root_chord or Fin_top_position > Cylinder_height ) :
            Fin_top_position = float(input(f"Invalid height the vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height:.3f} : "))
    Tip_chord = 0
    Fins_midpoint =float( Fin_top_position - (( Fin_height / 3 ) * ((Root_chord + ( 2 * Tip_chord ))/( Root_chord + Tip_chord))))
    Fins_moment = float( Total_Fins_mass * Fins_midpoint )
    print (f" * {Fins_midpoint:.3f} m is the midpoint of all the fins component")

elif Fin_type == "Clipped delta" :
    Fin_top_position = float(input(f"Enter the fins vertical position (m) , where it is measured from the bottom of the rockets body 0 m to the top of the fins root chord. The vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height:.3f} : "))
    while ( Fin_top_position < Root_chord or Fin_top_position > Cylinder_height ) :
            Fin_top_position = float(input(f"Invalid height the vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height:.3f} : "))
    Fins_midpoint =float( Fin_top_position - (( Fin_height / 3 ) * ((Root_chord + ( 2 * Tip_chord ))/( Root_chord + Tip_chord))))
    Fins_moment = float( Total_Fins_mass * Fins_midpoint )
    print (f" * {Fins_midpoint:.3f} m is the midpoint of all the fins component")

elif Fin_type == "Trapezoidal" :
    Fin_top_position = float(input(f"Enter the fins vertical position (m) , where it is measured from the bottom of the rockets body 0 m to the top of the fins root chord. The vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height:.3f} : "))
    while ( Fin_top_position < Root_chord or Fin_top_position > Cylinder_height ) :
            Fin_top_position = float(input(f"Invalid height the vertical position cannot be lower than {Root_chord} m as it would cause a part of the root chord to extend below the rockets bottom and it cannot be higher than {Cylinder_height:.3f} : "))
    Fins_midpoint =float( Fin_top_position - (( Fin_height / 3 ) * ((Root_chord + ( 2 * Tip_chord ))/( Root_chord + Tip_chord))))
    Fins_moment = float( Total_Fins_mass * Fins_midpoint )
    print (f" * {Fins_midpoint:.3f} m is the midpoint of all the fins component")
    

#################################################################################################################################################################################################################################################

if Number_of_fins % 2 == 0 :
    Span = 2 * ( Radius + Semi_span )
else :
    Span = 2 * math.cos(math.pi / (2 * Number_of_fins)) * (Radius + Semi_span)

# Tip to bottom conversions :

if Nose_type == "Hemispherical":
    Nose_cp_from_tip = 0.45 * Nose_length
else:
    base_area = math.pi * (Radius ** 2)

    def _nose_area(x):
        t = max(0.0, min(1.0, x / Nose_length))
        if Nose_type == "Conical":
            r = Radius * t
        elif Nose_type == "Parabolic":
            r = Radius * math.sqrt(t)
        elif Nose_type == "Tangent ogive":
            rho = (Nose_length ** 2 + Radius ** 2) / (2.0 * Radius)
            r = math.sqrt(max(0.0, rho ** 2 - (Nose_length - x) ** 2)) + Radius - rho
        elif Nose_type == "Long elliptical":
            r = Radius * math.sqrt(max(0.0, 1.0 - (1.0 - t) ** 2))
        elif Nose_type == "Haack series":
            theta = math.acos(max(-1.0, min(1.0, 1.0 - 2.0 * t)))
            r = Radius * math.sqrt(max(0.0, (theta - 0.5 * math.sin(2.0 * theta)) / math.pi))
        else:
            r = Radius
        return math.pi * (r ** 2)

    area_sum, _ = quad(_nose_area, 0.0, Nose_length)
    Nose_cp_from_tip = Nose_length - (area_sum / base_area)

Nose_cp_position = Total_height - Nose_cp_from_tip
Payload_cp_position = Nose_length
Avionics_cp_position = Nose_length + Payload_length
Upper_tank_cp_position = Nose_length + Payload_length + Avionics_length
Lower_tank_cp_position = Nose_length + Payload_length + Avionics_length + Upper_tank_length
Engine_cp_position = Nose_length + Payload_length + Avionics_length + Upper_tank_length + Lower_tank_length
Fins_cp_position = Nose_length + Payload_length + Avionics_length + Upper_tank_length + Lower_tank_length + Engine_length
print(f" * Nose CP is {Nose_cp_from_tip:.3f} m from the tip ({Nose_cp_position:.3f} m from the bottom).")

Barrowman_fin_area = ((Root_chord + Tip_chord) * Semi_span) / 2
Mid_chord_length = math.sqrt((Fin_sweep ** 2) + (Semi_span ** 2))
Fin_normal_force_weight_1 = 4 * (Barrowman_fin_area/(Body_diameter ** 2))
Fin_normal_force_weight_2 = 1 + math.sqrt(1 + (((2 * Mid_chord_length)/(Root_chord + Tip_chord))**2))
Fin_normal_force_weight = Number_of_fins * (Fin_normal_force_weight_1/Fin_normal_force_weight_2)
Fin_cp_offset_1 = Fin_sweep * ((Root_chord + (2 * Tip_chord))/(3 * (Root_chord + Tip_chord)))
Fin_cp_offset_2 = ((Root_chord + Tip_chord) - ((Root_chord * Tip_chord) / (Root_chord + Tip_chord))) / 6
Fin_cp_offset = Fin_cp_offset_1 + Fin_cp_offset_2
X_leading_root_nose_tip = Nose_length + (Cylinder_height - Fin_top_position)
Cp_station_nose_tip = X_leading_root_nose_tip + Fin_cp_offset
Total_normal_force_weight = 2 + Fin_normal_force_weight
Rocket_cp_tip = ((2 * Nose_cp_from_tip) + (Fin_normal_force_weight * Cp_station_nose_tip))/Total_normal_force_weight
Cp = Total_height - Rocket_cp_tip #(Bottom to top for Cp)

Total_surface_area = Exposed_cylinder_area + Nose_surface_area + Total_fins_surface_area
print(f" * {Total_surface_area:.3f} m² is the total surface area of the rocket thats exposed including the fins , nose and body.")
    
M = float( Total_height / 2 )
Q = float( Total_height / 4 )
Half_of_quarter = float( Q / 2 )
UPM = float( M + Half_of_quarter )
LPM = float( M - Half_of_quarter )

Total_mass = float( Engine_mass + Lower_tank_mass + Upper_tank_mass + Avionics_mass + Payload_mass + Nose_mass + Total_Fins_mass )
print(f" * {Total_mass:.3f} kg is the total mass of the entire rocket with every mass of each component combined.")
Cg_moment_sum = float( Engine_moment + Lower_tank_moment + Upper_tank_moment + Avionics_moment + Payload_moment + Nose_moment + Fins_moment  )
Cg = float(  Cg_moment_sum / Total_mass )
Static_margin_caliber = ( Cg - Cp ) / Body_diameter
print(f" * The Cp (centre of pressure) is approximately {Cp:.3f} m (metres) high in the rocket from the bottom to the top.")
print(f" * The Cg (centre of gravity) is approximately {Cg:.3f} m (metres) high in the rocket from the bottom to the top.")
print(f" * The static margin of the rocket is approximately {Static_margin_caliber:.3f} calibers.")
if Static_margin_caliber < -0.25 :
    print(f" * The rocket is strongly unstable as the Cp (centre of pressure) lies above the Cg (centre of gravity) in a bottom to nose tip configuration.")
elif Static_margin_caliber >= -0.25 and Static_margin_caliber <= -0.10 :
    print(f" * The rocket is marginally unstable as the Cp (centre of pressure) lies above the Cg (centre of gravity) in a bottom to nose tip configuration.")
elif Static_margin_caliber > -0.10 and Static_margin_caliber <= 0.10 :
    print(f" * The rocket is near neutral as the Cp (centre of pressure) lies on or slightly near to the Cg (centre of gravity) in a bottom to nose tip configuration.")
elif Static_margin_caliber > 0.10 and Static_margin_caliber <= 0.50 :
    print(f" * The rocket has a thin margin of neutral stability and tightly stable as the Cp (centre of pressure) lies slightly lower than the Cg (centre of gravity) in a bottom to nose tip configuration.")
elif Static_margin_caliber > 0.50 and Static_margin_caliber <= 1.00 :
    print(f" * The rocket is tightly stable as the Cp (centre of pressure) lies somewhat lower than the Cg (centre of gravity) in a bottom to nose tip configuration.")
elif Static_margin_caliber > 1.00 and Static_margin_caliber <= 2.00 :
    print(f" * The rocket is nominally stable as the Cp (centre of pressure) lies noticeably lower than the Cg (centre of gravity) in a bottom to nose tip configuration.")
elif Static_margin_caliber > 2.00 and Static_margin_caliber <= 3.00 :
    print(f" * The rocket is heavily stable as the Cp (centre of pressure) lies a lot lower than the Cg (centre of gravity) in a bottom to nose tip configuration.")
elif Static_margin_caliber > 3.00 :
    print(f" * The rocket is overly stable as the Cp (centre of pressure) lies a whole lot lower than the Cg (centre of gravity) in a bottom to nose tip configuration.")
print(f" * The new overall height of the rocket including the fin extrusions and after other changes is {Total_height:.3f} m (metres) .")
print(f" * The fin tip to tip span of the rocket with {Number_of_fins} fins is {Span:.3f} m (metres) .")
