import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
 
data = {
'Name': ['Eric Wanjala', 'Joshua', 'Michael  Chege', 'Dishon', 'Antony Sifuma', 'Martin Mutethia','Darius Lengala'],

'Link': ['CATHEDRAL-NAIROBI WEST', 'NAIROBI WEST-KAREN SS', 'KAREN SSNGONG HILLS', 'KAREN SS-DAGORETTI OFFICE','CATHEDRAL-NAIROBI WEST', 'NAIROBI WEST-KAREN SS', 'KAREN SSNGONG HILLS'],

'Cores': [2, 2, 1, 2, 1, 1, 2],

'Company': ['Safaricom', 'Jamii Telcom','Liquid Telcom', 'Airtel', 'Fon', 'Paix DC', 'CSquared'],

'Region': ['Nairobi', 'Coast', 'North Eastern', 'Central Rift', 'Mt. Kenya', 'West Kenya', 'South Nyanza'],

'Contact Person': ['Martin', 'Eric', 'Wilson', 'Joshua', 'Michael', 'Darius','Anthony'],

'Stage': ['Lead', 'Vetting', 'Conditional Certificate', 'Contract Sent (COA)','Vetting', 'Lead', 'Conditional Certificate'],
'Total Price': [240, 200, 350, 420, 600, 240, 200]
}

df = pd.DataFrame(data)

plt.figure(figsize=(10, 6)) 
plt.barh(df['Name'], df['Total Price'], color='skyblue') 
plt.xlabel('Total Price') 
plt.ylabel('Name') 
plt.title('Total Price for Each Contact Person')
plt.tight_layout()

plt.show()