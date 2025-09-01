import requests
import json
from datetime import datetime
import os
import random
from typing import List, Dict, Any, Optional,Generator
from collections import defaultdict
import time
import re

from cluster_article_config import *


# chunks = []
# for chunk in send_research_request("The Ultimate Guide to Private Jet Charter Services.Noted:must cite source URLs in fixed format:<title of news article>, <company name/publisher> Available at: <link>"):
#     chunks.append(chunk)

# # 合并所有数据
# full_report = ''.join(chunks)
# print("完整报告:")
# print(full_report)

i=0
for pillar in article_cluster:
    pillar_topic=pillar['pillar_topic']
    cluster_topic=pillar["cluster_topic"]

    for sub_topic in pillar["topics"]:
        is_pillar_topic = sub_topic.get("is_pillar_topic", False)
        title = sub_topic.get("title", "")
        cta = sub_topic.get("CTA", "")
        keywords = sub_topic.get("keywords", "")
        intent = sub_topic.get("intent", "")
        word_count = sub_topic.get("word_count", "")

        print(f"Pillar Topic: {pillar_topic}")
        print(f"Cluster Topic: {cluster_topic}")
        print(f"Is Pillar: {is_pillar_topic}")
        print(f"Title: {title}")
        print(f"CTA: {cta}")
        print(f"Keywords: {keywords}")
        print(f"Intent: {intent}")
        print(f"Word Count: {word_count}")
        print("-" * 50)




