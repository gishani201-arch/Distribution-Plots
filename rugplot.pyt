import seaborn as sns
import matplotlib.pyplot as plt

# Load the tips dataset
tips = sns.load_dataset('tips')

# Create a rugplot
sns.rugplot(data=tips, x='total_bill')
plt.show()