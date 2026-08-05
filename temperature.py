class Temperature:
    def __init__(self,celsius):
        self.celsius = celsius
        @staticmethod
        def to_fahrenheit(celsius):
            return (celsius * 9/5)+32
        def show_conversation(self):
            fahrenheit= Temperature.to_fahrenheit(self.celcius)
            print("Celcius:",self.celcius)
            print("Fahrenheit:",fahrenheit)
t=Temperature(20)
t.show_conversion()
