import StrikeAndDip as sd
import json
import math

file = open("Tests.json", "r")
tests = json.load(file)

for test_case in tests["test_cases"]:
    #Run test case
    result = sd.StrikeAndDip([test_case["input"]["P1"], test_case["input"]["P2"], test_case["input"]["P3"]])

    #Compare with reference
    if math.isclose(result["strike"], test_case["output"]["strike"]) and math.isclose(result["dip"], test_case["output"]["dip"]):
        print("pass\n")
    else:
        print("fail\n")