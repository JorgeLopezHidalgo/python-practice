from simple_data import sample_articles

counter = 1
for articles in sample_articles:
    # print(f"{counter}. {articles}")
    counter = counter + 1


sample_articles_enum = enumerate(sample_articles, start=1)
for counter, article in sample_articles_enum:
    print(f"{counter}. {articles}")
