import time
g = -9.81
position=0.000
end_data_number = int(input("Please enter the maximum number that will serve as a limit to the amount of time outputs will be displayed : ")) # Basically means the maximum amount of outputs you want.
data_number_tracker = 0
data_points = int(input("Enter the amount of points that is less than the maximum amount of outputs and also divisible with the maximum outputs : ")) # This is how many individual points of data you want at equal intervals from the maximum output to be displayed.
mass = float(input("Enter missle mass (kg) : "))
thrust = float(input("Enter engine thrust (Newtons) : "))
rho = 1.22
Cd = 0.75
A = 0.1



if data_points>end_data_number:
    print("THE AMOUNT OF  POINTS THAT THE DATA IS SHOWN IN CANNOT BE BIGGER THAN THE AMOUNT OF OUTPUTS AND RERUN THE PROGRAM!!!")
    exit()
    
if end_data_number % data_points !=  0:
    print("FIX THE AMOUNT OF POINTS SO ITS DIVISIBLE BY MAXIMUM OUTPUTS AND RERUN THE PROGRAM!!!!")
    exit()
    
    
v = float(input("Please enter initial velocity amount : "))
dt =  float(input("Please enter the amount which time increases in seconds it can also be in decimals : "))
t=0
increment = end_data_number//data_points
previous_time = time.time() # This first timestamp time stamps the first time
accumulator = 0.0
outputs_printed = 0
while data_number_tracker < end_data_number: 
    current_time = time.time() # This is the second timestamp that gets time stamped after the condition above, where the data number tracker is less than the maximum number of outputs. If data number tracker exceeds the end data number the program will be affected in a bad way.
    frame_time = current_time - previous_time # Shows how much real world time passed .
    previous_time = current_time # This replaces the value of the previous time current time updating it .
    accumulator += frame_time #This variable adds frame time to itself .
    while  accumulator >= dt : # Adds the newly measured real-world elapsed time to the accumulated real-world time.
        
        F_gravity = mass * g
        F_thrust = thrust
        drag = 0.5 * rho * Cd * A * v * abs (v)
        F_drag = -drag if v > 0 else drag
        
        net_force = F_thrust + F_gravity + F_drag
        a = net_force / mass
        
        t += dt
        position += v * dt + 0.5 * a * dt * dt
        v += a * dt 
        accumulator -= dt
        data_number_tracker += 1
      
        if  data_number_tracker % increment == 0: # If statement that confirms wether the another output can be printed
            outputs_printed += 1
            print(f" [{outputs_printed}]  {t:.3f} seconds, {position:.3f} metres") # Final print statement that displays the selected values in output .
            if outputs_printed >= data_points:
                     print("SIMULATION SUCCESSFULLY RUN")  # Final statement that indicates the simulation has been run sucesfully .
                     break
                 
 
                     
    if outputs_printed >= data_points:
        break

                    
                
                 
                 
                
                
