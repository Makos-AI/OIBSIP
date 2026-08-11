#Practicing functions:
#BMI Calculator, beginner
def main():
    name = input("Enter your name: ")
    (weight, height) = getValues()
    print("Values added")
    print("Calculating bmi...")    
    BMI = calculate_BMI(weight, height)
    print("Calculation complete.\n Evaluating...")
    BMIClassification = evaluateBMI(BMI)
    print
    print(f"Hello {name}.\nThe value of your BMI is {BMI.2f}. BMI Classification:{BMIClasification} ")



def calculate_BMI(w, h):
    bmi = w / (h ** 2) #Formula for calculating the bmi of a person, weight divided by height times height  
    return bmi 

def getValues() : #Get values of the inputs from user 
    w = float(input("Enter your weight(kg): \n"))
    h = float(input("Enter your height(m): \n"))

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