class Solution(object):
    def convertTemperature(self, celsius):
        my_list = []
        kelvin = round((celsius + 273.15), 5)
        Fahrenheit =round((celsius * 1.80 + 32.00), 5)
        my_list.append(kelvin)
        my_list.append(Fahrenheit)
        return my_list
