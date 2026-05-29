def temperature_convertator():
   try:
      unit = input("Whst do you want to convert? C or F ").upper()
      temp = float(input("Enter temperature "))

      if unit == "C":

         fahrenheit = (temp * 9 / 5) + 32
         print(f"{temp:.2f} C = {fahrenheit:.2f} F") 
      elif unit == "F":

         celsius = (temp - 32) * 5 / 9
         print(f"{temp:.2f}F = {celsius:.2f} C")
      else:
         print("Error! Enter F or C only!")

   except ValueError:
      print("Error enter number")

temperature_convertator()