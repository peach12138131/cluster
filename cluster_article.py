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
from cluster_article_config import query_openai_model

date_str = datetime.now().strftime("%Y%m%d")
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
# 创建带日期的输出目录
output_dir = f"./output/{date_str}"
os.makedirs(output_dir, exist_ok=True)


i=0
for pillar in article_cluster:
    # 构建原始log回溯
    raw_content = ""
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


        search_query=f"Please search for topics related to private jets, business charter flights, and aviation charter services.topic:{title}"
        chunks = []
        for chunk in send_research_request("The Ultimate Guide to Private Jet Charter Services.Noted:must cite source URLs in fixed format:<title of news article>, <company name/publisher> Available at: <link>"):
            chunks.append(chunk)

        # 合并所有数据
        full_report = ''.join(chunks)
        print("完整报告:")
        print(full_report)

        #
        final_report=full_report



        # seo改写流程1，提取关键字
        keywords_prompt = keywords_designer_prompt.format(pillar_topic,' ,'.join(cluster_topic),title,cta,intent,is_pillar_topic,final_report)
        keywords = query_openai_model(keywords_prompt, "", openai_key, temperature=1.0)
        print(keywords)

        # 2生成metadata
        metadata_prompt = seo_matadata.format(pillar_topic,' ,'.join(cluster_topic),title,cta,intent,is_pillar_topic,f"{date_str} Recent article" +final_report)
        metadata = query_openai_model(metadata_prompt, "", openai_key, temperature=1.0)
        print(metadata)

        # 3重写
        seo_rewrite = seo_rewrite_prompt.format(final_report, metadata)
        seo_article = query_openai_model(seo_rewrite, "", openai_key, temperature=1.0)

        # 植入链接
        seo_link_prompt = seo_link.format(seo_article)
        final_seo_article = query_openai_model(seo_link_prompt, "", openai_key, temperature=1.0)

        final_seo_article = f"keywords\n{keywords}\n\n{final_seo_article}"

        log_content = f"collected news \n{final_report} \n \nkeywords\n{keywords}\n\n"

        if final_seo_article:
            jetbay_seo_dir = os.path.join(output_dir, 'JETBAY')
            os.makedirs(jetbay_seo_dir, exist_ok=True)
            seo_filename = os.path.join(jetbay_seo_dir, 'JETBAY', f'seo_article{title}_{timestamp}.txt')
            with open(seo_filename, 'w', encoding='utf-8') as f:
                f.write(final_seo_article)

            # 同时保存原始研究内容
            raw_filename = f"{output_dir}/raw_research{title}_{timestamp}.txt"
            with open(raw_filename, 'w', encoding='utf-8') as f:
                f.write(log_content)
        else:
            print(f" 第 {title} 条新闻文章生成失败")






