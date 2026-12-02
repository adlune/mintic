import pandas as pd
import matplotlib.pyplot as plt
from itertools import combinations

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

def generate_candidates(frequent, k):
    # candidates of size k from the frequent itemsets of size k-1
    frequent_set = set(frequent)
    candidates = set() # same candidate isn't added twice

    # join two frequent itemsets whose union has size k
    for i in range(len(frequent)):
        for j in range(i + 1, len(frequent)):
            union = frequent[i] | frequent[j]
            if len(union) == k:
                # if any subset of size k-1 isn't frequent, the candidate can't be frequent either
                all_frequent = True
                for subset in combinations(union, k - 1):
                    if frozenset(subset) not in frequent_set:
                        all_frequent = False
                        break

                if all_frequent:
                    candidates.add(union)

    return list(candidates)

def apriori(transactions, min_support=0.05, max_len=None, verbose=False):
    if min_support <= 0 or min_support > 1:
        raise ValueError('min_support must be greater than 0 and lower or equal to 1')

    results = [] # (itemset, support)

    # level 1, every item is a candidate
    items = set()
    for transaction in transactions:
        items.update(transaction)
    candidates = [frozenset([item]) for item in items]

    k = 1
    while len(candidates) > 0 and (max_len is None or k <= max_len):
        # support is only counted for the candidates that survive
        frequent = []
        for candidate in candidates:
            candidate_support = support(transactions, candidate)
            if candidate_support >= min_support:
                frequent.append(candidate)
                results.append((candidate, candidate_support))

        if verbose:
            print(f'k={k}: {len(candidates)} candidates, {len(frequent)} frequent')

        # next level
        k += 1
        candidates = generate_candidates(frequent, k)

    # highest to lowest support
    frequent_itemsets = pd.DataFrame(results, columns=['itemsets', 'support'])
    frequent_itemsets = frequent_itemsets.sort_values('support', ascending=False).reset_index(drop=True)

    return frequent_itemsets

def plot_itemsets(frequent_itemsets, top_n=10):
    # itemsets with highest support
    top = frequent_itemsets.sort_values('support', ascending=False).head(top_n)

    # labels
    labels = [', '.join(sorted(itemset)) for itemset in top['itemsets']]

    plt.figure(figsize=(10, 5))
    plt.barh(labels, top['support'])
    plt.gca().invert_yaxis() # highest support at the top
    plt.title(f'Top {len(top)} itemsets frecuentes')
    plt.xlabel('Soporte')
    plt.ylabel('Itemsets')
    plt.tight_layout()
    plt.show()

