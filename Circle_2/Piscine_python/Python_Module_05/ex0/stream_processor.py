from abc import ABC, abstractmethod
from typing import Any


class DataProcessor (ABC):

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass


class NumericProcessor(DataProcessor):

    def process(self, data: Any) -> str:
        return f"Processing data: {data}"

    def validate(self, data: Any) -> bool:
        try:
            len(data)
            sum(data)
            return True
        except:
            return False
    
    def format_output(self, result: str) -> str:
        result_size = len(result)
        result_sum = sum(result)
        result_avg = result_sum / result_size
        return f"Processed {result_size} numeric values, sum={result_sum}, avg={result_avg}"


class TextProcessor(DataProcessor):

    def process(self, data: Any) -> str:
        return f"Processing data: \"{data}\""

    def validate(self, data: Any) -> bool:
        try:
            data.split()
            return True
        except:
            return False
    
    def format_output(self, result: str) -> str:
        result_char = len(result)
        result_word = len(result.split())
        return f"Processed text: {result_char} characters, {result_word} words"


class LogProcessor(DataProcessor):

    def process(self, data: Any) -> str:
        return f"Processing data: {data}"

    def validate(self, data: Any) -> bool:
        try:
            data.split()
            return True
        except:
            return False
    
    def format_output(self, result: str) -> str:
        return f"[ALERT] ERROR level detected:"


if __name__ == "__main__":
    Num = NumericProcessor()
    Text = TextProcessor()
    Log = LogProcessor()

    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===")
    
    data_1 = [1, 2, 3, 4, 5]

    print("\nInitializing Numeric Processor...")
    print(Num.process(data_1))

    if Num.validate(data_1):
        print("Validation: Numeric data verified")
        print("Output:", Num.format_output(data_1))
    else:
        print("Validation: Numeric data not verified")

    data_2 = "Hello Nexus World"

    print("\nInitializing Text Processor...")
    print(Text.process(data_2))

    if Text.validate(data_2):
        print("Validation: Text data verified")
        print("Output:", Text.format_output(data_2))
    else:
        print("Validation: Text data not verified")

    data_3 = "\"ERROR: Connection timeout\""
    data_3_mess = "ERROR level detected: Connection timeout"

    print("\nInitializing Log Processor...")
    print(Log.process(data_3))

    if Log.validate(data_3):
        print("Validation: Log entry verified")
        print("Output:", Log.format_output(data_3_mess),"Connection timeout")
    else:
        print("Validation: Log entry not verified")

    print("\n=== Polymorphic Processing Demo ===")

    print("\nProcessing multiple data types through same interface...")

    print(f"Result 1: {Num.format_output(data_1)}")
    print(f"Result 2: {Text.format_output(data_2)}")
    print(f"Result 3: {Log.format_output(data_3)}System ready ")

    print("\nFoundation systems online. Nexus ready for advanced streams.")
