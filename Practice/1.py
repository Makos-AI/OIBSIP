#Practicing functions:
#BMI Calculator, beginner
def main():
    name = input("Enter your name: ")
    (weight, height) = getValues()
    print("Values added\n")
    print("Calculating bmi...\n")    
    BMI = calculate_BMI(weight, height)
    print("Calculation complete.\n Evaluating...\n")
    BMIClass = evaluateBMI(BMI)
    print()
    print(f"Hello {name}.\nThe value of your BMI is {BMI}. BMI Classification:{BMIClass} ")



def calculate_BMI(w, h):
    bmi = w / (h ** 2) #Formula for calculating the bmi of a person, weight divided by height times height  
    return bmi 

def getValues() : #Get values of the inputs from user 
    try:
        w = float(input("Enter your weight(kg): \n"))
        h = float(input("Enter your height(m): \n"))
        
        while True: 
            if w  <= 0 or h <= 0:        
                print("ERROR: Value cannot be negative, or zero. Thank you. please retry")
                w = float("Enter your weight(kg): \n")
                h = float("Enter your height(m): \n")   
                
            else: 
                break    

    
    except ValueError:
        print("ERROR: The weight and height entered must be in numeric values. Try again")
        getValues()    
    return w, h     


def evaluateBMI(bmi):
    if bmi > 0 and bmi <= 18.5 :
        bmiCategory = "Underweight"
        
    elif bmi >= 18.5 and bmi <= 24.9:
        bmiCategory = "Normal weight"
        
    elif bmi >= 25 and bmi <= 29.9:
        bmiCategory = "Overweight"
        
    elif bmi >= 30:
        bmiCategory = "Obese"       
    else: # bmi is less than 0 or equal to zero
        print("Invalid BMI. ") 
             
        
    return bmiCategory      


main()