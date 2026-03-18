              #STRING UTILITIES

from zrts_string_utils import string_format  
from zrts_string_utils import string_cleaner
from zrts_string_utils import string_checker


text = "  Learning   Python  is 2  Much  Fun "

print("Uppercase:", string_format.to_upper(text))
print("Lowercase:", string_format.to_lower(text))

print("Clean text:", string_cleaner.remove_extra_spaces(text))

print("Contains numbers:", string_checker.contains_numbers(text))
print("Character count:", string_checker.count_characters(text))
print("Word count:", string_checker.count_words(text))



            # FILES UTILITIES

from zrts_files_utils import file_reader
from zrts_files_utils import file_writer
from zrts_files_utils import file_checker


file_writer.write_file("sample.txt", "Hello from python community")
print("File exists:", file_checker.file_exists("sample.txt"))

content= file_reader.read_file("sample.txt")
print("File content:" , content)

print(file_checker.create_folder("test_folder"))


            #DATETIME UTILITIES
         
from zrts_datetime_utils import date_formatter
from zrts_datetime_utils import date_calculator
from zrts_datetime_utils import time_utils


print("Current Date:", date_formatter.get_current_date())
print("Formatted DateTime:", date_formatter.format_datetime())

print("Days Between:", date_calculator.days_between("2026-03-6", "2026-03-13"))

print("Current Time:", time_utils.get_current_time())
print("Current Hour:", time_utils.get_hour())


            # MATH UTILITIES 

from zrts_math_utils.number_utils import is_even, is_odd, is_prime
from zrts_math_utils.statistics_utils import average, median
from zrts_math_utils.calculation_helpers import add, subtract, multiply, divide, percentage


def main():
    print("Number Utilities:")        #NUMBER UTILITIES
    print("Is 10 even?", is_even(10))
    print("Is 7 odd?", is_odd(7))
    print("Is 13 prime?", is_prime(13))
    print()

    numbers = [10,20,30,40,50]         # STATISTICS UTILITIES
    print("Statistics Utilities:")
    print("Numbers:", numbers)
    print("Average:", average(numbers))
    print("Median:", median(numbers))
    print()

    print("Calculation Helpers:")       # CALCULATION HELPERS
    print("5 + 3 =", add(5,3))
    print("10 - 7 =", subtract(10,7))
    print("4 * 6=", multiply(4,6))
    print("20 / 4=", divide(20,4))
    print("Percentage of 25 out of 200=", percentage(25,200))

if __name__== "__main__":
        main()


            # LOGGING PACKAGE

from zairotics_logger import get_logger

logger = get_logger("system.log")  #GET LOGGER

logger.info("Application started")  # INFO MESSAGE

logger.warning("This is warning")  # WARNING MESSAGE

logger.error("This is an error")    # ERROR MESSAGE

print("Logging completed")


              # CONFIGURATION PACKAGE
            
from zairotics_config import Config

config = Config("config.json")  # CREATE CONFIGURATION OBJECT


print("App Name:", config.get("app_name"))  ## Read configuration values
print("Version:", config.get("version"))

# READ ENVIRONMENT VARIABLE
print("Environment DB Host:", config.get_env("DB_HOST", "Not Set"))


                # FILE UTILITIES PACKAGE
from zairotics_file_utils import (
    read_file,
    write_file,
    file_exists,
    create_directory
)

print(create_directory("data")) # CREATE DIRECTORY

print(write_file("data/sample.txt", "Hello Zairotics!")) # WRITE FILE

print("File exists:", file_exists("data/sample.txt"))   # CHECK FILE

content = read_file("data/sample.txt")       # READ FILE
print("File content:", content)
  

                 # VALIDATION PACKAGE
from zairotics_validator import (
    is_email_valid,
    is_phone_valid,
    is_numeric,
    is_string
)

#CHECK MAIL
print("Email Valid:", is_email_valid("test@example.com"))

#CHECK PHONE
print("Phone Valid:", is_phone_valid("9876543210"))

#CHECK NUMERIC
print("Is Numeric:", is_numeric("12345"))

#CHECK STRING
print("Is String:", is_string("Hello"))


              # API RESPONSE PACKAGE

from zairotics_response import success_response, error_response, to_json

response1 = success_response(             # SUCCESS RESPONSE
    message="User fetched successfully",
    data={"id": 1, "name": "Sakshi"}
)

print("Success Response:")
print(to_json(response1))


response2 = error_response(         # ERROR RESPONSE
    message="User not found",
    data=None
)

print("\nError Response:")
print(to_json(response2))



                    # HTTP REQUEST PACKAGE

from zairotics_http import get_request, post_request

# GET Request
print("GET Request:")
response = get_request("https://jsonplaceholder.typicode.com/posts/1")
print(response)

# POST Request
print("\nPOST Request:")
response = post_request(
    "https://jsonplaceholder.typicode.com/posts",
    data={"title": "Zairotics", "body": "Hello", "userId": 1}
)
print(response)


                 # AUTHENTICATION PACKAGE

from zairotics_auth import (
    generate_token,
    verify_token,
    hash_password,
    check_password
)

# Ex User ID
user_id = 1

# Generate Token
token = generate_token(user_id)
print("Generated Token:")
print(token)

# Verify Token
print("\nToken Verification:")
print(verify_token(token))

# Password Hashing
password = "mypassword"
hashed = hash_password(password)
print("\nHashed Password:")
print(hashed)

# Password Check
print("\nPassword Match:")
print(check_password("mypassword", hashed))


           # SECURITY UTILITES PACKAGE
    
from zairotics_security import (
    encrypt_data,
    decrypt_data,
    hash_text,
    generate_token,
    secure_random_string
)

# ENCRYPTION
secret = "Hello Zairotics"

encrypted = encrypt_data(secret)
print("Encrypted:", encrypted)

decrypted = decrypt_data(encrypted)
print("Decrypted:", decrypted)

# HASH
print("Hash:", hash_text("mypassword"))

# TOKEN GENERATION
print("Token:", generate_token())

# SECURE RANDOM STRING
print("Random String:", secure_random_string())





 









