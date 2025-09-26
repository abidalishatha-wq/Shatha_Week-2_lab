
    
        # 1. Prompt the user for temperature in Fahrenheit
        fahrenheit = float(input("Enter the temperature in Fahrenheit: "))
        # Convert Fahrenheit to Celsius using the formula: C = (F - 32) * 5/9
        celsius = (fahrenheit - 32) * 5/9
        
        # Round the result to two decimal places for readability
        celsius = round(celsius, 2)

        print(f"The temperature {fahrenheit}°F is equal to {celsius}°C.")

        # 2. Add conditions to check for extreme temperatures
        
        if celsius > 50:
            print("Warning: This temperature is extremely hot.")
        elif celsius < -30:
            print("Warning: This temperature is extremely cold.")
        else:
            print("This temperature is within a normal range.")





    