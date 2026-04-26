from pyspark import SparkConf, SparkContext

if __name__ == '__main__':
    conf = SparkConf().setAppName("WordCountHellpWorld")
    #通过conf创建SparkContext
    sc = SparkContext(conf=conf)

    # wordcount单词计数
    #读取文件
    file_rdd = sc.textFile("hdfs://192.168.144.101:8020/input/words.txt")
    #将单词进行切割，得到一个集合
    words_rdd = file_rdd.flatMap(lambda line: line.split(" "))
    #映射，将单词映射为元组
    word_one_rdd = words_rdd.map(lambda word: (word, 1))
    #聚合，将相同单词的元组进行聚合
    word_count_rdd = word_one_rdd.reduceByKey(lambda a, b: a + b)
    print(word_count_rdd.collect())
