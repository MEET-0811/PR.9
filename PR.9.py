import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class SalesDataAnalyzer:
    def __init__(self):
        self.data = None

    def load_data(self, file_path):
        try:
            self.data = pd.read_csv(file_path)
            print("Dataset loaded successfully!\n")
        except Exception as e:
            print("Error loading file:", e)

    def explore_data(self):
        if self.data is None:
            print("Load data first.\n")
            return
        print("\n--- First 5 Rows ---")
        print(self.data.head())
        print("\n--- Dataset Info ---")
        print(self.data.info())
        print("\n--- Description ---")
        print(self.data.describe())

    def clean_data(self):
        if self.data is None:
            print("Load data first.\n")
            return
        print("\nMissing values before cleaning:")
        print(self.data.isnull().sum())

        self.data.dropna(inplace=True)

        if 'Date' in self.data.columns:
            self.data['Date'] = pd.to_datetime(self.data['Date'])

        print("\nData cleaned successfully.\n")

    def perform_math_operations(self):
        if self.data is None:
            print("Load data first.\n")
            return
        if 'Sales' in self.data.columns:
            self.data['Sales_Tax'] = self.data['Sales'] * 0.10
            self.data['Total_Sales'] = self.data['Sales'] + self.data['Sales_Tax']
            print("\nMathematical operations applied.\n")
            print(self.data.head())

    def search_sort_filter(self):
        if self.data is None:
            print("Load data first.\n")
            return

        print("\n1. Filter by Region")
        print("2. Sort by Sales")
        choice = input("Enter choice: ")

        if choice == "1":
            region = input("Enter region name: ")
            print(self.data[self.data['Region'] == region])

        elif choice == "2":
            print(self.data.sort_values(by='Sales', ascending=False))

    def descriptive_statistics(self):
        if self.data is None:
            print("Load data first.\n")
            return
        print("\n--- Descriptive Statistics ---")
        print(self.data[['Sales', 'Profit']].describe())

    def visualize_data(self):
        if self.data is None:
            print("Load data first.\n")
            return

        print("\n1. Bar Plot (Sales by Product)")
        print("2. Line Plot (Sales over Time)")
        print("3. Histogram (Sales)")
        print("4. Box Plot (Profit by Region)")
        choice = input("Choose visualization: ")

        if choice == "1":
            self.data.groupby('Product')['Sales'].sum().plot(kind='bar')
            plt.title("Sales by Product")
            plt.ylabel("Sales")
            plt.show()

        elif choice == "2":
            self.data.sort_values('Date').plot(x='Date', y='Sales', kind='line')
            plt.title("Sales Over Time")
            plt.show()

        elif choice == "3":
            plt.hist(self.data['Sales'], bins=10)
            plt.title("Sales Distribution")
            plt.show()

        elif choice == "4":
            sns.boxplot(x='Region', y='Profit', data=self.data)
            plt.title("Profit by Region")
            plt.show()

    def save_visualization(self):
        if self.data is None:
            print("Load data first.\n")
            return

        self.data.groupby('Region')['Sales'].sum().plot(kind='pie', autopct='%1.1f%%')
        plt.title("Sales Share by Region")
        plt.savefig("sales_by_region.png")
        plt.close()
        print("Visualization saved as sales_by_region.png\n")


def main():
    analyzer = SalesDataAnalyzer()

    while True:
        print("\n====== Data Analysis & Visualization Program ======")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            path = input("Enter CSV file path: ")
            analyzer.load_data(path)

        elif choice == "2":
            analyzer.explore_data()

        elif choice == "3":
            analyzer.perform_math_operations()
            analyzer.search_sort_filter()

        elif choice == "4":
            analyzer.clean_data()

        elif choice == "5":
            analyzer.descriptive_statistics()

        elif choice == "6":
            analyzer.visualize_data()

        elif choice == "7":
            analyzer.save_visualization()

        elif choice == "8":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()