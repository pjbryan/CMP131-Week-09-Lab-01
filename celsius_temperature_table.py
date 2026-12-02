# PJ Bryan
# CMP-131-80230
# Week 09
# Lab 01
# Assignment 09
# 11/06/2026


# Function: Celsius to Fahrenheit conversion
def celsius(fahrenheit):
  convertedTemp = 5 / 9 * (fahrenheit - 32) 
  return (convertedTemp)

# Main function
def main():

  # Program table and dividers
  divider1 = "*******************"
  divider2 = "---------------------------"
  print ("CELSIUS TEMPERATURE TABLE", divider1)
  print("Fahrenheit     Celsius")
  print("----------------------")

  # Display Fahrenheit temperatures from 0 through 20 in Celsius
  for fahrenheit in range(0, 21):
    converted_temp = celsius(fahrenheit)
    print(f"{fahrenheit:<14}{converted_temp:.2f}")


main()