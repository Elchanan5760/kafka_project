from sklearn.datasets import fetch_20newsgroups

class Interesting:
    @staticmethod
    def get_interesting():
        interesting_categories = ['alt.atheism',
                                 'comp.graphics',
                                 'comp.os.ms-windows.misc',
                                 'comp.sys.ibm.pc.hardware',
                                 'comp.sys.mac.hardware',
                                 'comp.windows.x',
                                 'misc.forsale',
                                 'rec.autos',
                                 'rec.motorcycles',
                                 'rec.sport.baseball']

        newsgroups_interesting = fetch_20newsgroups(subset= 'all',categories=interesting_categories)
        print(newsgroups_interesting)
        return newsgroups_interesting