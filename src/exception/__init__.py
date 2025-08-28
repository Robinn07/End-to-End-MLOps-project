import sys 
import logging 

def error_message_detail(error: Exception, error_detail: sys) -> str:
    """
     
    Extracts detailed error information including file name, line number, and the error message.
    :param error : The exception that occured  
    :param error_detail: the sys module to  access traceback details. 
    :return: A formatted error message string .
    """
    #extract traceback details (exception information)
    _, _, exc_tb = error_detail.exc_info() # sys.exc_info() returns a tuple: (exc_type, exc_value, traceback)

    #get the file name where the exception occured 
    file_name = exc_tb.tb_frame.f_code.co_filename  # exc_tb.tb_frame → gives the stack frame where the error occurred.

                                                    # .f_code → gives the code object for that frame.

                                                    # .co_filename → the file path of the script where the error occurred. 

    #create formatted error message string with file name, line number, and actual error
    line_number = exc_tb.tb_lineno # tb_lineno → line number in the file where the exception happened.
    error_message = f"Error occured in python script: [{file_name}] at line number [{line_number}]: {str(error)}"

    # Logging error for better tracking 
    logging.error(error_message)

    return error_message


class MyException(Exception):


    def __init__(self, error_message: str, error_detail: sys):
            """Initializes the USVisaexception with a detailed error message
            :param error_message: A string describing the error 
            :param error_detail: the sys odule to access traceback details"""

            # Call the super class constructor wiht the error message 
            super().__init__(error_message)

            # Format the detailed error message using the error_message_detail func
            self.error_message = error_message_detail(error_message, error_detail)

    def __str__(self) -> str:
         """Returns the string represnetation of the error message"""
         return self.error_message



