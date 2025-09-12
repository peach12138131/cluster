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


j=0
for pillar in article_cluster:
    # 构建原始log回溯
    raw_content = ""
    pillar_topic=pillar['pillar_topic']
    cluster_topic=pillar["cluster_topic"]

    i = 0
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
        for chunk in send_research_request(search_query):
            chunks.append(chunk)

        # 合并所有数据
        full_report = ''.join(chunks)
        print("完整报告:")
        

        
        final_report=full_report
        
        safe_pillar = re.sub(r'[<>:"/\\|?*\s ]', '_', pillar_topic)  # 注意添加了 \s 和空格
        safe_title = re.sub(r'[<>:"/\\|?*\s ]', '_', title)
        safe_title = safe_title.strip('_')
        safe_pillar=safe_pillar.strip('_')

        print(safe_pillar, safe_title)



        # seo改写流程1，提取关键字
        keywords_prompt = keywords_designer_prompt.format(pillar_topic,' ,'.join(cluster_topic),title,cta,intent,is_pillar_topic,f"current time is {date_str} and Recent article \n"+final_report)
        keywords = query_gpt_model(keywords_prompt, "", claude_key, temperature=1.0)
        print(keywords)

        # 2生成metadata
        metadata_prompt = seo_matadata.format(pillar_topic,' ,'.join(cluster_topic), title,cta,intent,is_pillar_topic, f"current time is {date_str} and Recent article \n " +final_report)
       
        metadata = query_gpt_model(metadata_prompt, "", claude_key, temperature=1.0)
        print(metadata)

        # 3重写
        seo_rewrite = seo_rewrite_prompt.format(final_report, metadata)
        seo_article = query_openai_model(seo_rewrite, "", openai_key, temperature=1.0)

        # 植入链接
        seo_link_prompt = seo_link.format(pillar_topic,' ,'.join(cluster_topic),title,cta,intent,is_pillar_topic,seo_article)
        final_seo_article = query_openai_model(seo_link_prompt, "", openai_key, temperature=1.0)

        final_seo_article = f"keywords\n{keywords}\n\n{final_seo_article}"

        log_content = f"collected news \n{final_report} \n \nkeywords\n{keywords}\n\n"
        i=i+1
        j=j+1
        if final_seo_article:
            safe_pillar = re.sub(r'[<>:"/\\|?*\s ]', '_', pillar_topic)
            safe_title = re.sub(r'[<>:"/\\|?*\s ]', '_', title)
            safe_title = safe_title.strip('_')
            safe_pillar = safe_pillar.strip('_')
            jetbay_seo_dir = os.path.join(output_dir, 'JETBAY')
            os.makedirs(jetbay_seo_dir, exist_ok=True)


            pillar_dir = os.path.join(jetbay_seo_dir, safe_pillar)
            os.makedirs(pillar_dir, exist_ok=True)

            seo_filename = os.path.join(pillar_dir, f'{safe_title}_{timestamp}.txt')
            with open(seo_filename, 'w', encoding='utf-8') as f:
                f.write(final_seo_article)

           
        else:
            print(f" 第 {title} 条新闻文章生成失败")

    if j ==2:
        break


