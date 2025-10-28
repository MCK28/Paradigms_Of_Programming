# seconds_since_midnight() should return the number of seconds since midnight.
# pass 3 integers to the function representing the current time of day
# (i.e. the current time represented by the current hour, minute, and seconds)
# Assume that hour is an integer from 0 (midnight) to 23 (23pm), and
# assume minutes and seconds are integer from 0 to 59.
# Test your function will actual time. For example, if the current time is
# 15:40:25, you will pass 15, 40 and 25 to the seconds_since_midnight() function


def seconds_since_midnight(hour, minute, seconds):
    hour_in_secs = hour*3600
    minute_in_secs = minute*60
    return hour_in_secs + minute_in_secs + seconds


result= seconds_since_midnight(13, 45, 42)
print(result)