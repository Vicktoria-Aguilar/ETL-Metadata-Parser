# Vicktoria Aguilar
# Data Scripting Amazon Metadata Extraction

''' OBJECTIVE: Convert Amazon metadata into relational SQL tables

1. extract a metadata record from the data file
  A. extract a product from the record and write the output to the output file
  B. extract similarity and write the output to the file
  C. extract category from record
  D. extract review and write the output to the file
  E. insert into product values (1,'0827229534','396585','Patterns of Preaching: A Sermon Sampler','Book')

Metadata Example:
    Id:   15
    ASIN: 1559362022
    title: Wake Up and Smell the Coffee
    group: Book
    salesrank: 518927
    similar: 5  1559360968  1559361247  1559360828  1559361018  0743214552
    categories: 3
    |Books[283155]|Subjects[1000]|Literature & Fiction[17]|Drama[2159]|United States[2160]
    |Books[283155]|Subjects[1000]|Arts & Photography[1]|Performing Arts[521000]|Theater[2154]|General[2218]
    |Books[283155]|Subjects[1000]|Literature & Fiction[17]|Authors, A-Z[70021]|( B )[70023]|Bogosian, Eric[70116]
    reviews: total: 8  downloaded: 8  avg rating: 4
        2002-5-13  cutomer: A2IGOA66Y6O8TQ  rating: 5  votes:   3  helpful:   2
        2002-6-17  cutomer: A2OIN4AUH84KNE  rating: 5  votes:   2  helpful:   1
        2003-1-2  cutomer: A2HN382JNT1CIU  rating: 1  votes:   6  helpful:   1
        2003-6-7  cutomer: A2FDJ79LDU4O18  rating: 4  votes:   1  helpful:   1
        2003-6-27  cutomer: A39QMV9ZKRJXO5  rating: 4  votes:   1  helpful:   1
        2004-2-17  cutomer:  AUUVMSTQ1TXDI  rating: 1  votes:   2  helpful:   0
        2004-2-24  cutomer: A2C5K0QTLL9UAT  rating: 5  votes:   2  helpful:   2
        2004-10-13  cutomer:  A5XYF0Z3UH4HB  rating: 5  votes:   1  helpful:   1

Example Output:
Id:   15
ASIN: 1559362022
  title: Wake Up and Smell the Coffee
  group: Book
  salesrank: 518927

  output: insert into product (id, asin, title, group, salesrank) values (15, 1559362022, 'Wake Up and Smell the Coffee', 'Book', 518927)
  output: insert into similarity (source, target) values (1559362022, 1559360968)
  output: insert into similarity (source, target) values (1559362022, 1559360968)
  output: insert into similarity (source, target) values (1559362022, 1559360968)
  output: insert into similarity(source, target) values (1559362022, 1559360968)
  output: insert into similarity(source, target) values (1559362022, 1559360968)
'''


'''
insert into category (id, type) values (<id>, <type>)
'''


'''
input: 2004-10-13  cutomer:  A5XYF0Z3UH4HB  rating: 5  votes:   1  helpful:   1

output: insert into reviews (date, customer, rating, votes, helpful) values ('2004-10-13', 'A5XYF0Z3UH4HB', 5, 1, 1)
'''


def extract(product_id, lst, stop_key_word, fn):
    index = 0
    while index < len(lst) and not lst[index].strip().startswith(stop_key_word): index += 1
    return fn(product_id, lst[:index]), lst[index:]

# Reads metadata file and splits into product records
def main():
    with open('amazon-meta.txt') as f: # Opens metadata file
        record = [] # Variable to store all lines of a record

        for line in f: # Read file by line
            line = line.strip() # Remove any whitespace
            if line.startswith('Id:') and record: # Detects start of new record / end of previous
                extract_record(record)  # Calls extract_record method and passes previous record
                record = [line] # Then starts new record
            elif line:
                record.append(line) # Ignore empty lines
        if record:
            extract_record(record)  # Passes previous record so we need one more call to get last

# Extracts product info, similar products, categories, and reviews
def extract_record(record):
    if len(record) == 0 or not record[0].startswith('Id:') or record[len(record) - 1].startswith('discontinued'):
        return # Skips empty, invalid, or discontinued records

    product_id = record[0].split(':')[1].strip() # Splits off Id number (now product id)

    # Extract product
    product, record = extract(product_id, record, 'similar:', create_product)
    # Sends everything before 'similar' to create_product and returns unprocessed lines to record

    # Extract similarity
    similar, record = extract(product_id, record, 'categories:', create_similarity)

    # Extract categories
    categories, record = extract(product_id, record, 'reviews:', create_category)

    # Extract reviews
    reviews = create_reviews(record) # Record only contains review lines so call directly

# Builds the product SQL INSERT statement
def create_product(product_id, record): # Record contains ASIN, title, group, salesrank
    prefix = "insert into product"
    dictionary = create_dictionary(record)  # Convert metadata to dictionary
    column_names = "(" + ",".join(dictionary.keys()) + ")" # Create list of column names in ()

    values = [] # Initialize list to hold corresponding column values

    for key, value in dictionary.items(): # Loop through dictionary

        if 'title' == key or 'group' == key: # Adds '' to title and group
            value = "'" + value + "'"
        values.append(value) # Adds to values list

    values = "(" + ",".join(values) + ")" # Convert to list in ()

    print(prefix, column_names, "values", values)
    # insert into product (asin,title,group,salesrank) values (1559362022,'Wake Up and Smell the Coffee','Book',518927)

def create_similarity(product_id, lst):
    prefix = "insert into similarity (source, target) values ("
    dictionary = create_dictionary(lst)
    for key, value in dictionary.items():
        values = list(map(lambda token: token.strip(), value.split()[1:]))
        for v in values:
            print(prefix + product_id + "," + v + ")")
            print(prefix + product_id + "," + v + ")")

def create_category(product_id, lst):
    for string in lst:
        print(string)

def create_reviews(lst):
    for string in lst:
        print(string)

def create_dictionary(record):
    dictionary = {}

    for line in record:
        key, value = extract_key_value(line)
        dictionary[key.lower()] = value # Lowercase

    return dictionary

def extract_key_value(line):
    t = tuple(map(lambda token: token.strip(), line.split(':'))) # Removes values
    return t[0], t[1]


main()






