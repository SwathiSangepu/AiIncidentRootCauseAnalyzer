def load_logs():

    logs = []

    with open("HDFS_2k.log", "r", encoding="utf-8") as file:

        for line in file.readlines()[:50]:

            logs.append(line.strip())

    return logs