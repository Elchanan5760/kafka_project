from sklearn.datasets import fetch_20newsgroups

class NotInteresting:
    @staticmethod
    def get_not_interesting():
        not_interesting_categories=['rec.sport.hockey',
         'sci.crypt',
         'sci.electronics',
         'sci.med',
         'sci.space',
         'soc.religion.christian',
         'talk.politics.guns',
         'talk.politics.mideast',
         'talk.politics.misc',
         'talk.religion.misc']
        newsgroups_not_interesting = fetch_20newsgroups(subset='all', categories=not_interesting_categories)
        return newsgroups_not_interesting