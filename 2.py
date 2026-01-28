total_seconds = 4500
hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60
print(f"Result: {hours} Hours, {minutes} Minutes, {seconds} Seconds")