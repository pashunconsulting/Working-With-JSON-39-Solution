import json
with open ('clean_data/results.json') as json_file:
    results = json.load (json_file)

total_2004 = 0
for result in results:
    if result ['year'] == 2004:
        total_2004 += result ['number_of_medals']
print (total_2004, 'medals were awarded in 2004')
