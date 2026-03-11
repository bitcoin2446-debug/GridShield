def check_rules(command):

    register=command["register"]
    value=command["value"]

    if register==1 and value>500:
        return "CRITICAL: TRANSFORMER OVERVOLTAGE"

    if register==2 and (value<49 or value>51):
        return "WARNING: FREQUENCY INSTABILITY"

    if register==3 and value not in [0,1]:
        return "CRITICAL: BREAKER MANIPULATION"

    return "SAFE"