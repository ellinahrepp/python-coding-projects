"""
Name : final_project.py
Author : Ellie Repp
Created : 7/29/25
Course: CIS189
IDE : Python IDLE
Description : This program asks the user to input information about classes, 
calculates the weighted and unweighted GPA for those classes, and outputs the 
information within a GUI.

Academic Honesty: I attest that this is my original work. I have not used 
unauthorized source code, either modified or unmodified.
"""

import tkinter as tk
import unittest

class GPA:
    def __init__(self, classname= "", letter_grade= "", credit= 0, weighted= 0):
        self.class_name= classname
        self.letter_grade= letter_grade
        self.credit= credit
        self.weight= weighted
        self.class_tuple= []

    def letter_to_grade(self):
        """Converts letter grade and calculates its scaled value on a 4 and 5 point scale"""
        global letter_grade_dict
        self.class_tuple.append(self.letter_grade)
        self.class_tuple.append(letter_grade_dict.get(self.letter_grade))
        if self.weight== "Yes" or self.weight== "yes" or self.weight== "YES":
            self.weight= 1
        else:
            self.weight= 0
        x= letter_grade_dict.get(self.letter_grade) + self.weight
        self.class_tuple.append(x)

    def create_tuple(self):
        """Creates a tuple containing entered information"""
        self.class_tuple.append(self.class_name)
        self.letter_to_grade()
        self.class_tuple.append(self.credit)
        return(self.class_tuple)

    def calculate_gpa(self, classes):
        """Calculates the overall GPA based on the information entered for each class previously
        :param classes: Contains the information about the classes
        """
        w_total= 0
        uw_total= 0
        creditsum= 0
        n= 1
        for x in classes:
            w_total+= float(x[3])*float(x[4])
            uw_total+= float(x[2])*float(x[4])
            creditsum+= float(x[4])
        global w_gpa



        w_gpa= round(w_total/creditsum, 3)
        global uw_gpa
        uw_gpa= round(uw_total/creditsum, 3)
        tk.Label(m, text= "Your weighted GPA is "+str(w_gpa)).grid(row= 9, column= 0, columnspan= 2, sticky= "ew")
        tk.Label(m, text= "Your unweighted GPA is "+str(uw_gpa)).grid(row= 10, column= 0, columnspan= 2, sticky= "ew")
        for x in classes:
            class_label= tk.Label(m, text= f"Class {n}: {x[0]}, Grade: {x[1]}, Credits: {x[4]}")
            class_label.grid(row= (10+n), column= 0, columnspan= 2, sticky= "ew")
            n+= 1

    def __str__(self):
        return f"Class: {self.class_name}, Grade: {self.letter_grade}, Credits: {self.credit}, Weight: {self.weight}"

        
        
def add_class():
    """Takes the information entered in the GUI, checks to see if the input is valid, and clears the entry widgets"""
    letter_label= tk.Label(m, text= "").grid(row= 9, column= 0, columnspan= 2, sticky= "ew")
    credit_label= tk.Label(m, text= "").grid(row= 10, column= 0, columnspan= 2, sticky= "ew")
    weight_label= tk.Label(m, text= "").grid(row= 11, column= 0, columnspan= 2, sticky= "ew")
    name= class_name.get()
    letter= letter_grade.get()
    credit= credits_earned.get()
    weighted= weight.get()
    x= 0
    try:
        global letter_grade_dict
        if not(letter in letter_grade_dict):
            letter_label= tk.Label(m, text= "Please enter a valid letter grade")
            letter_label.grid(row= 9, column= 0, columnspan= 2, sticky= "ew")
            print("letter grade")
            x= 1/0
    except:
        return
    try:
        if not(credit.isdigit()):
            credit_label= tk.Label(m, text= "Please enter a valid credit value")
            credit_label.grid(row= 10, column= 0, columnspan= 2, sticky= "ew")
            print("credit")
            raise ValueError
    except:
        return
    try:
        if not(weighted== "Yes" or weighted== "No" or weighted== "yes" or weighted== "no" or weighted== "YES" or weighted== "NO"):
            weight_label= tk.Label(m, text= "Please enter a valid input: 'Yes' or 'No'")
            weight_label.grid(row= 11, column= 0, columnspan= 2, sticky= "ew")
            print("weight")
            raise ValueError



    except:
        return
    gpa= GPA(name, letter, credit, weighted)
    class_list.append(gpa.create_tuple())
    class_name.delete(0, tk.END)
    letter_grade.delete(0, tk.END)
    credits_earned.delete(0, tk.END)
    weight.delete(0, tk.END)
    
    

w_gpa= 0
uw_gpa= 0

letter_grade_dict= {
        "a+": 4, "A+": 4, "a": 4, "A": 4, "a-": 3.67, "A-": 3.67,
        "b+": 3.33, "B+": 3.33, "b": 3, "B": 3, "b-": 2.67,
        "B-": 2.67, "c+": 2.33, "C+": 2.33, "c": 2, "C": 2,
        "c-": 1.67, "C-": 1.67, "d+": 1.33, "D+": 1.33, "d": 1,
        "D": 1, "d-": 0.67, "D-": 0.67, "f": 0, "F": 0 }

#program code above
#############################################
#unittest code below
"""
class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.class_example= GPA("Math", "A+", 1, "Yes")

    def tearDown(self):
        del self.class_example

    def test_object_created_required_attributes(self):
        class_example= GPA()
        self.assertEqual(class_example.class_name, "")
        self.assertEqual(class_example.letter_grade, "")
        self.assertEqual(class_example.credit, 0)
        self.assertEqual(class_example.weight, 0)

    def test_object_created_all_attributes(self):
        class_example= GPA("Math", "A+", 1, "Yes")
        self.assertEqual(class_example.class_name, "Math")
        self.assertEqual(class_example.letter_grade, "A+")
        self.assertEqual(class_example.credit, 1)
        self.assertEqual(class_example.weight, "Yes")

    def test_str(self):
        expected_string= "Class: Math, Grade: A+, Credits: 1, Weight: Yes"
        self.assertEqual(str(self.class_example), expected_string)

    def test_letter_to_grade_appends_correct_values_weighted(self):
        self.class_example.letter_to_grade()
        expected_values= ["A+", 4, 5]
        self.assertEqual(self.class_example.class_tuple, expected_values)

    def test_letter_to_grade_appends_correct_values_unweighted(self):
        class_example= GPA("Literacy", "A", 1, "No")
        class_example.letter_to_grade()



        expected_values= ["A", 4, 4]
        self.assertEqual(class_example.class_tuple, expected_values)

    def creates_tuple_correctly(self):
        expected_tuple= ["Math", "A+", 4, 5, 1]
        self.assertEqual(self.class_example.create_tuple(), expected_tuple)
"""
if __name__ == "__main__":
    class_list= []
    w= GPA()
    m= tk.Tk()
    m.title("GPA Calculator")
    frame= tk.Frame(m)
    tk.Label(m, text= "Enter information for a class, then click the button below").grid(row= 0, column= 0, columnspan= 2, sticky= "ew")
    tk.Label(m, text= "Class Name:").grid(row=1, column= 0)
    class_name= tk.Entry(m)
    class_name.grid(row= 1, column= 1)
    tk.Label(m, text= "Letter Grade:").grid(row= 2, column= 0)
    letter_grade= tk.Entry(m)
    letter_grade.grid(row= 2, column= 1)
    tk.Label(m, text= "Credits:").grid(row= 3, column= 0)
    credits_earned= tk.Entry(m)
    credits_earned.grid(row= 3, column= 1)
    tk.Label(m, text= "AP/IB/College Class? ('Yes' or 'No')").grid(row= 4, column= 0)
    weight= tk.Entry(m)
    weight.grid(row= 4, column= 1)
    tk.Button(m, text= "Add Class", command= add_class).grid(row= 5, column= 0, columnspan= 2, sticky= "ew")
    tk.Label(m, text= "Click 'Calculate GPA' below when all classes are added").grid(row= 6, column= 0, columnspan= 2, sticky= "ew")
    tk.Button(m, text= "Calculate GPA", command= lambda: w.calculate_gpa(class_list)).grid(row= 7, column= 0, columnspan= 2, sticky= "ew")
    tk.Button(m, text= "Exit", command= m.destroy).grid(row= 8, column= 0, columnspan= 2, sticky= "ew")
    letter_label= tk.Label(m, text= "").grid(row= 9, column= 0, columnspan= 2, sticky= "ew")
    credit_label= tk.Label(m, text= "").grid(row= 10, column= 0, columnspan= 2, sticky= "ew")
    weight_label= tk.Label(m, text= "").grid(row= 11, column= 0, columnspan= 2, sticky= "ew")
    m.mainloop()
