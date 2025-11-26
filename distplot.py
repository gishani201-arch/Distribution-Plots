import seaborn as sns
import matplotlib.pyplot as plt

# Load the tips dataset
tips = sns.load_dataset('tips')

# Create a distplot of the 'total_bill' column
sns.displot(tips['total_bill'])
plt.show()