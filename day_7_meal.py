"""
Objective: Implement a time-based decision algorithm.
1. Input Specification:
The program must prompt the user for the current time.
Expected Format: HH:MM (e.g., 7:00, 07:30, 18:45).
Data Type: String.
2. The Engineering Challenge (Data Conversion):
Problem: Mathematical logic cannot directly compare time strings (like "07:30") with numerical ranges.
Requirement: You must implement a helper function named convert that transforms the HH:MM string format into a decimal number (float).
Logic Hint: 7:30 equals 7.5 hours. 7:15 equals 7.25 hours. You need to apply the formula to convert minutes (base 60) into decimal (base 10).
3. Business Logic (Time Intervals): Once you have the calculated "decimal time", apply the following conditions:
Breakfast time: Between 7.0 and 8.0.
Lunch time: Between 12.0 and 13.0.
Dinner time: Between 18.0 and 19.0.
4. Output Specification:
If the time falls within one of the intervals, print the corresponding meal name.
If it falls outside the intervals (e.g., 10:00 or 22:00), the program must exit silently (print nothing).
🛡️ Staff Protocol Challenge
To meet the senior criteria, ensure:
Your convert function uses Type Hinting (it receives a str and returns a float).
You use the .split(":") method to separate hours from minutes.
"""
def main() -> None:
    """
    Main function. Take input from user and call convert(time).
    """
    hour = (input("Type the time at this moment: ")).strip()
    hour_convert = convert(hour)
    if 7 <= hour_convert <= 8:
        print("breakfast time")
    elif 12 <= hour_convert <= 13:
        print("lunch time")
    elif 18 <= hour_convert <= 19:
        print("dinner time")
    else:
        return 
        
def convert(time: str) -> float:
    """
    Convert the time in hours to float. e.g. 07:30 -> 7.5 ; 10:20 -> 10.33.
    """
    hours,minutes = time.split(":")
    hour_to_dec = float(hours) + float(minutes)/60
    return hour_to_dec

if __name__ == "__main__": #I didnt know this method
    main()

