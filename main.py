from monokeys import Keys
import csv
import datetime
import os

links = [      #INPUT A LINKS TO TELEGRAM CHANNELS YOU WANT TO PARSE
    "https://t.me/pytnproject 
]

k = Keys()
results = []

for link in links:
	try:
		count = k.alive.members_count(link)
		results.append((link,count,"OK"))
	except Exception as e:
		results.append((link,None,str(e)))

output_dir = "TYPE_YOUR_PATH" #YOURPATH TO OUTPUT CSV
base_name = "telegram_subs" 

os.makedirs(output_dir,exist_ok=True)

timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"{base_name}_{timestamp}.csv"
full_path = os.path.join(output_dir,filename)

with open(full_path,"w",newline="",encoding="utf-8") as f:
	writer = csv.writer(f)
	writer.writerow(["link","subscribers","status"])
	writer.writerows(results)

print(f"Done. {len(results)} rows saved to {full_path}")
