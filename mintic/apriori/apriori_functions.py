GROCERIES_PATH = "../../data/groceries.csv"

def load_transactions(path=GROCERIES_PATH):
    transactions = []

    # the csv doesn't have a header and each row has a different number of products, so it's easier to read it line by line instead of using pandas
    with open(path) as file:
        for line in file:
            # empty lines aren't transactions, so they are skipped
            if line.strip() == '':
                continue

            # we use split to separate the products by commas
            # we use strip to remove the spacing and extra spaces (some products have extra spaces at the end)
            # empty items (like in 'milk,,bread') are ignored
            products = [product.strip() for product in line.split(',') if product.strip() != '']
            # set removes repeated products in the same transaction
            transactions.append(set(products))

    return transactions

def support(transactions, itemset):
    if len(transactions) == 0:
        raise ValueError('Transactions list is empty')

    # set to compare with transactions
    itemset = set(itemset)

    # check if the itemset is a subset of each transaction
    count = 0
    for transaction in transactions:
        if itemset.issubset(transaction):
            count += 1

    # support
    return count / len(transactions)

