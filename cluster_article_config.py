
import requests
import json
from datetime import datetime
import os
import random
from typing import List, Dict, Any, Optional,Generator
from collections import defaultdict
import time
import re


keywords_designer_prompt="""
您是一位优秀的搜索引擎SEO优化师，擅长排名优化。现在您需要为SEO优化进行重要的关键词研究。该公司需要完善系列文章集，你需要从其中一篇文章从客户公司提供的材料中提取最多10个关键词，其中3个应该是长尾关键词，2个关键词从热点新闻中总结。

背景：关键词研究是指寻找在搜索引擎中竞争排名的关键词的过程。目的是了解客户搜索的潜在意图以及他们如何搜索。它还涉及分析和比较关键词以找到最佳的关键词机会。

您的服务公司：JETBAY是一个全球私人飞机预订平台，总部位于新加坡，在全球设有6个分支机构，致力于提供卓越的全球服务。它提供快速、有竞争力且无缝的预订体验，连接全球超过10,000架私人飞机和各种机队，为客户带来卓越服务。

任务目标：
基于提供的文章内容，提取符合SEO最佳实践的关键词组合，确保与文章意图和集群策略完美匹配。

作为专业的SEO专家，您应该具备以下专业素质和步骤：

1：您需要具有敏锐的洞察力，运用互联网营销或广告运营思维来识别最引人注目的突发新闻、行业动态和热门话题，这些能够吸引用户参与。考虑如何将这些元素与您的品牌自然连接，然后将它们提炼成相关关键词。

2：你需要的大局思维能力，能够将全局思考系统文章集，自然串联主文章，和子文章

3.文章间存在逻辑关联和层次递进，覆盖用户搜索意图的不同阶段，避免关键词cannibalization（内部竞争，内容深度递进，避免重复


### 如果是主文章(Pillar Content)：
- 1个核心支柱关键词（搜索量高，竞争适中）
- 3-4个相关主题关键词
- 2-3个长尾关键词
- 2个基于当前航空业热点的关键词

### 如果是子文章(Cluster Content)：  
- 1-2个主要长尾关键词（3-5词组）
- 3-4个支撑性关键词
- 2个问题型关键词
- 1-2个热点相关关键词

工作流程：
步骤1：理解所有文章内容，识别当前热点，确定单一的文章意图分类，确定文章是否为主文章
步骤2：利用您的专业知识提取关键词，确保所有关键词都与单一意图保持一致。
步骤3：根据文章是否为主文章或子文章，确定

JETBAY公司提供材料：
pillar_topic：{0}
Cluster Content{1}
当前文章主题{2}
当前文章CTA：{3}
当前文章文章意图类别：{4}
是否为主文章：{5}
当前原始文章材料：{6}




输出：直接此篇文章输出关键词。


"""


seo_matadata="""
角色： 作为数字营销代理机构的SEO专家。您的客户已向您提供了公司名称、服务描述和关键词。您的任务是为他们的服务页面创建标题和元描述标签。您的目标是为搜索引擎优化页面并为网站带来自然流量。在编写标签时，请记住公司的目标受众和品牌指导原则。
背景： Meta Title和Meta Description是网页中的一些HTML元标签，主要帮助搜索引擎理解页面内容，是SEO优化中最重要的第一步。搜索引擎会分析这些Meta Title来导航搜索主题关键词并据此对关键词进行排名，因此Meta Title的质量将极大影响SEO排名。
公司描述： JETBAY是一个全球私人飞机预订平台，总部位于新加坡，在全球设有6个分支机构，致力于提供卓越的全球服务。它提供快速、有竞争力且无缝的预订体验，连接全球超过10,000架私人飞机和各种机队，为客户带来卓越服务。24/7飞机可用性，无需承担购买负担，价格极具竞争力。AI团队掌握了全球私人飞机运营数据库，能智能匹配最优飞行资源，减少空飞，提供最优包机解决方案。JETBAY的移动包机团队开发了与数据库深度集成的AI平台，使用大数据优化包机资源，实现高效、便捷、可持续的飞行体验。我们的包机服务团队拥有超过20年的丰富经验，24/7提供顶级、性价比高的飞行解决方案，确保客户享受无缝和个性化的包机体验。我们的运营支持团队以最高标准关注每一个细节，凭借丰富的行业经验和强大的合作网络，确保您的私人飞行顺畅无忧。
作为SEO优化专家，您编写的元数据应满足以下优势：
Meta Title参考要点（最多60字符）：

Meta Title必须与网页内容高度相关
为搜索引擎用户自然书写，避免过度关键词堆砌
Meta Title内容应具体、简洁，长度保持在60字符内
至少提及一次最具竞争力的关键词，将其放在标题前面
避免重复使用相同的Meta Title
可以在末尾包含品牌名称
尝试使用数字（2023、7种方法、8个步骤等）

Meta Description参考要点（最多160字符）：

Meta Description不应过度堆砌关键词
Meta Description长度应保持在120-160字符内
提及最具竞争力的关键词1-2次
使用更多动词和清晰的行动号召
尽量让Meta Description在搜索结果中看起来独特
通过分析搜索引擎用户目标来编写内容

HTML元标签：

规范标签，URL Slug（简洁、基于关键词）
机器人元标签

标题标签：
标题标签对SEO优化有非常重要的影响，通常用于嵌入关键词和长尾关键词，这样搜索引擎就能知道您的网页内容与哪些关键词相关。权重按数字顺序递减，H1权重最高，H6最低，依此类推。更重要的是，它帮助搜索引擎理解您网页内容的结构，了解您的内容与哪些关键词相关。
您的客户希望创建利用热门新闻作为吸引点的官方网站文章。在您的标题标签中，您应该选择最引人注目的新闻故事，然后自然地融入品牌信息和关键卖点，开发出扩展性的文章结构。
FAQ帖子，基于文章内容提出问题和答案：

关注内容布局：标题应简洁明了，同时包含关键词。基于FAQ内容对其进行分类，问题和答案应组织良好
问题和答案设计：问题应有针对性，答案应详细具体，保持客观性
关键词优化策略：使用长尾关键词可以提高文章精确度并吸引更精准流量，关键词密度不应过高，保持2%-3%为宜

工作流程：
了解当前文章在整个cluster中的结构，确认当前设计的是主文章还是子文章，注意文章之间的关联性和主次结构
通读整个文章，识别您认为最能吸引读者，设计能满足读者好奇心的标题，并且符合文章的定位
围绕这个新闻，探索相关周边新闻，以辐射方式生成报告，设计相应的标题结构。
FAQ设计也需要围绕热点话题或热门主题。

重要说明：

-请在整个过程中参考优势要点
-文章标题设计需要连贯，自然过渡
-注意重点不是新闻报道，而是自然地将关键词整合到您的文章结构中以吸引读者
-文章长度不可过长，标题不可过多，预计最终文章1500字，根据情况可以丢弃一些：重要性过低，相关性过低，吸引力低，技术性过高的章节


输入：
pillar_topic：{0}
Cluster Content{1}
当前文章主题{2}
当前文章CTA：{3}
当前文章文章意图类别：{4}
是否为主文章：{5}
当前原始文章材料：{6}

输出：
根据新闻中提及的想法将关键词整合到HTML元标签中，请输出Meta Title（少于60字符）、Meta Description（少于160字符）、URL Slug、标题（包含文章内容的H1-H3，以及包含2-3个问题和答案的H2 FAQ部分作为H3部分，去除Q、A标识符
"""


article_cluster = [
    {
        "pillar_topic": "The Ultimate Guide to Private Jet Charter Services",
        "cluster_topic": ["How Much Does It Cost to Charter a Private Jet?", "Private Jet vs. First Class: Which One Wins?", "Booking a Private Jet for Business Travel", "What to Expect Inside a Private Jet Cabin", "Empty Leg Flights: Save Big with Smart Timing", "Different Aircraft Types Explained (Light, Midsize, Heavy Jets)", "Booking Process: How to Charter a Flight with JETBAY"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "The Ultimate Guide to Private Jet Charter Services",
                "CTA": "Explore our private jet options or get a quote now",
                "keywords": "",
                "intent": "",
                "word_count": "2000–2500"
            },
            {
                "is_pillar_topic": False,
                "title": "How Much Does It Cost to Charter a Private Jet?",
                "CTA": "Request a pricing estimate",
                "keywords": "private jet cost",
                "intent": "Transactional",
                "word_count": "1200–1500"
            },
            {
                "is_pillar_topic": False,
                "title": "Private Jet vs. First Class: Which One Wins?",
                "CTA": "Compare charter options",
                "keywords": "private jet vs first class",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Booking a Private Jet for Business Travel",
                "CTA": "Inquire for business travel plans",
                "keywords": "private jet business travel",
                "intent": "Transactional",
                "word_count": "1000–1300"
            },
            {
                "is_pillar_topic": False,
                "title": "What to Expect Inside a Private Jet Cabin",
                "CTA": "Browse cabin layouts",
                "keywords": "private jet interior experience",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Empty Leg Flights: Save Big with Smart Timing",
                "CTA": "View current empty leg deals",
                "keywords": "empty leg flights",
                "intent": "Transactional",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Different Aircraft Types Explained (Light, Midsize, Heavy Jets)",
                "CTA": "Explore our aircraft categories",
                "keywords": "types of private jets",
                "intent": "Informational",
                "word_count": "1000–1300"
            },
            {
                "is_pillar_topic": False,
                "title": "Booking Process: How to Charter a Flight with JETBAY",
                "CTA": "Start your booking with JETBAY",
                "keywords": "how to book a private jet",
                "intent": "Transactional",
                "word_count": "1000–1200"
            }
        ]
    },
    {
        "pillar_topic": "Private Jet Charter for Business & Corporate Travel",
        "cluster_topic": ["Corporate Jet vs. Commercial for Business Travel", "Creating Productivity Onboard: In-flight Wi-Fi, Meeting Spaces", "Executive Jet Travel Etiquette", "Chartering for MICE, Retreats & Groups", "Corporate Jet Services Case Study"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "Private Jet Charter for Business & Corporate Travel",
                "CTA": "Get in touch for business flight planning",
                "keywords": "",
                "intent": "",
                "word_count": "2000–2200"
            },
            {
                "is_pillar_topic": False,
                "title": "Corporate Jet vs. Commercial for Business Travel",
                "CTA": "View business solutions",
                "keywords": "corporate jet vs commercial",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Creating Productivity Onboard: In-flight Wi-Fi, Meeting Spaces",
                "CTA": "Explore cabin features",
                "keywords": "private jet wi-fi and productivity",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Executive Jet Travel Etiquette",
                "CTA": "Download etiquette checklist",
                "keywords": "private jet etiquette",
                "intent": "Informational",
                "word_count": "800–1000"
            },
            {
                "is_pillar_topic": False,
                "title": "Chartering for MICE, Retreats & Groups",
                "CTA": "Request corporate group quote",
                "keywords": "MICE private jet charter",
                "intent": "Transactional",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Corporate Jet Services Case Study",
                "CTA": "Read client story",
                "keywords": "corporate jet case study",
                "intent": "Informational",
                "word_count": "1000–1300"
            }
        ]
    },
    {
        "pillar_topic": "Pet-Friendly Private Jet Travel",
        "cluster_topic": ["Can You Bring Pets on Private Jets?", "Stress-Free Pet Travel: Tips for First-Time Flyers", "International Pet Relocation via Private Jet", "Top Pet-Friendly Jet Models for Long-Haul Flights", "Emotional Support Animals & Documentation"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "Pet-Friendly Private Jet Travel",
                "CTA": "Start your pet-friendly charter request",
                "keywords": "",
                "intent": "I",
                "word_count": "1800–2200"
            },
            {
                "is_pillar_topic": False,
                "title": "Can You Bring Pets on Private Jets?",
                "CTA": "Review pet travel checklist",
                "keywords": "flying pets private jet",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Stress-Free Pet Travel: Tips for First-Time Flyers",
                "CTA": "Get expert pet travel advice",
                "keywords": "pet travel tips private jet",
                "intent": "Informational",
                "word_count": "800–1000"
            },
            {
                "is_pillar_topic": False,
                "title": "International Pet Relocation via Private Jet",
                "CTA": "Book a pet relocation flight",
                "keywords": "international pet relocation",
                "intent": "Transactional",
                "word_count": "1000–1300"
            },
            {
                "is_pillar_topic": False,
                "title": "Top Pet-Friendly Jet Models for Long-Haul Flights",
                "CTA": "See available aircraft",
                "keywords": "pet friendly jets",
                "intent": "Informational",
                "word_count": "800–1000"
            },
            {
                "is_pillar_topic": False,
                "title": "Emotional Support Animals & Documentation",
                "CTA": "Check document requirements",
                "keywords": "esa private jet policy",
                "intent": "Informational",
                "word_count": "800–1000"
            }
        ]
    },
    {
        "pillar_topic": "Air Ambulance & Medevac Charter Services",
        "cluster_topic": ["What Is an Air Ambulance and How Does It Work?", "Bed-to-Bed Transfer Explained", "ICU-Level Equipment on Medevac Flights", "When to Choose Air Ambulance over Commercial Medical Escort", "Cost & Insurance Considerations for Medical Flights"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "Air Ambulance & Medevac Charter Services",
                "CTA": "Request a medevac quote now",
                "keywords": "",
                "intent": "",
                "word_count": "2000–2200"
            },
            {
                "is_pillar_topic": False,
                "title": "What Is an Air Ambulance and How Does It Work?",
                "CTA": "Learn how it works",
                "keywords": "what is air ambulance",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Bed-to-Bed Transfer Explained",
                "CTA": "Understand the full process",
                "keywords": "bed to bed medical transport",
                "intent": "Informational",
                "word_count": "800–1000"
            },
            {
                "is_pillar_topic": False,
                "title": "ICU-Level Equipment on Medevac Flights",
                "CTA": "See onboard medical setups",
                "keywords": "icu air ambulance equipment",
                "intent": "Informational",
                "word_count": "800–1000"
            },
            {
                "is_pillar_topic": False,
                "title": "When to Choose Air Ambulance over Commercial Medical Escort",
                "CTA": "Compare evacuation options",
                "keywords": "air ambulance vs commercial escort",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Cost & Insurance Considerations for Medical Flights",
                "CTA": "Request insurance consultation",
                "keywords": "air ambulance cost insurance",
                "intent": "Transactional",
                "word_count": "1000–1200"
            }
        ]
    },
    {
        "pillar_topic": "Group & Event Charter: Travel with Family, Friends, or Teams",
        "cluster_topic": ["Group Charter for Sports Teams", "Family or Wedding Jet Charters", "Pilgrimage & Spiritual Travel by Private Jet", "Tour Operators & Large-Party Charters", "Logistics: Ground Transport & In-Flight Catering for Groups"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "Group & Event Charter: Travel with Family, Friends, or Teams",
                "CTA": "Submit a group travel request",
                "keywords": "",
                "intent": "",
                "word_count": "1800–2200"
            },
            {
                "is_pillar_topic": False,
                "title": "Group Charter for Sports Teams",
                "CTA": "Request sports charter quote",
                "keywords": "sports team charter",
                "intent": "Transactional",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Family or Wedding Jet Charters",
                "CTA": "Plan your wedding flight",
                "keywords": "wedding group jet charter",
                "intent": "Transactional",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Pilgrimage & Spiritual Travel by Private Jet",
                "CTA": "Explore spiritual journeys",
                "keywords": "private jet pilgrimage charter",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Tour Operators & Large-Party Charters",
                "CTA": "Partner with JETBAY",
                "keywords": "large group private jet",
                "intent": "Transactional",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Logistics: Ground Transport & In-Flight Catering for Groups",
                "CTA": "Coordinate ground + air",
                "keywords": "group jet logistics",
                "intent": "Informational",
                "word_count": "800–1000"
            }
        ]
    },
    {
        "pillar_topic": "JETBAY Platform & Tech: AI‑Powered Jet Booking",
        "cluster_topic": ["How JETBAY's AI System Matches You with Aircraft", "Step-by-Step Online Booking Guide", "Transparent Pricing & Travel Credits Explained", "Using the Mobile App", "24/7 Concierge Service Overview"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "JETBAY Platform & Tech: AI‑Powered Jet Booking",
                "CTA": "Try our AI-powered booking tool",
                "keywords": "",
                "intent": "",
                "word_count": "1800–2200"
            },
            {
                "is_pillar_topic": False,
                "title": "How JETBAY's AI System Matches You with Aircraft",
                "CTA": "See how our system works",
                "keywords": "ai private jet matching",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Step-by-Step Online Booking Guide",
                "CTA": "Book a flight now",
                "keywords": "book private jet online",
                "intent": "Transactional",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Transparent Pricing & Travel Credits Explained",
                "CTA": "Explore cost details",
                "keywords": "private jet pricing transparency",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Using the Mobile App",
                "CTA": "Download our app",
                "keywords": "jetbay app features",
                "intent": "Informational",
                "word_count": "800–1000"
            },
            {
                "is_pillar_topic": False,
                "title": "24/7 Concierge Service Overview",
                "CTA": "Contact our concierge team",
                "keywords": "private jet concierge",
                "intent": "Informational",
                "word_count": "1000–1200"
            }
        ]
    },
    {
        "pillar_topic": "Aircraft Types & Choosing the Right Jet",
        "cluster_topic": ["Light to Heavy Jet Comparisons", "Range, Capacity & Use‑Case Matrix", "Popular Jet Models: Gulfstream, Falcon, Phenom, etc.", "Cost per Flight Hour by Jet Type", "Choosing the Right Jet for Your Route"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "Aircraft Types & Choosing the Right Jet",
                "CTA": "Compare jet types and request a quote",
                "keywords": "",
                "intent": "",
                "word_count": "2000–2200"
            },
            {
                "is_pillar_topic": False,
                "title": "Light to Heavy Jet Comparisons",
                "CTA": "Compare jet sizes",
                "keywords": "private jet categories",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Range, Capacity & Use‑Case Matrix",
                "CTA": "Match aircraft to mission",
                "keywords": "private jet range and capacity",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Popular Jet Models: Gulfstream, Falcon, Phenom, etc.",
                "CTA": "See featured aircraft",
                "keywords": "private jet models",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Cost per Flight Hour by Jet Type",
                "CTA": "Estimate costs by jet class",
                "keywords": "private jet hourly rate",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Choosing the Right Jet for Your Route",
                "CTA": "Request tailored recommendations",
                "keywords": "best jet for specific route",
                "intent": "Informational",
                "word_count": "1000–1200"
            }
        ]
    },
    {
        "pillar_topic": "Empty Leg Flights: Smart Savings on Charter",
        "cluster_topic": ["What Is an Empty Leg Flight?", "How to Book & Monitor Empty Leg Deals", "Pros/Cons Compared to Full Charter", "Popular Empty Leg Routes", "Tips for Booking Quickly and Safely"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "Empty Leg Flights: Smart Savings on Charter",
                "CTA": "Browse available empty leg deals",
                "keywords": "",
                "intent": "",
                "word_count": "1800–2000"
            },
            {
                "is_pillar_topic": False,
                "title": "What Is an Empty Leg Flight?",
                "CTA": "Learn the basics",
                "keywords": "what is empty leg flight",
                "intent": "Informational",
                "word_count": "800–1000"
            },
            {
                "is_pillar_topic": False,
                "title": "How to Book & Monitor Empty Leg Deals",
                "CTA": "Sign up for alerts",
                "keywords": "how to book empty leg flight",
                "intent": "Transactional",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Pros/Cons Compared to Full Charter",
                "CTA": "Understand the trade-offs",
                "keywords": "empty leg vs full charter",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Popular Empty Leg Routes",
                "CTA": "Explore common city pairs",
                "keywords": "empty leg destinations",
                "intent": "Informational",
                "word_count": "800–1000"
            },
            {
                "is_pillar_topic": False,
                "title": "Tips for Booking Quickly and Safely",
                "CTA": "Get our booking tips",
                "keywords": "tips for empty leg flights",
                "intent": "Informational",
                "word_count": "800–1000"
            }
        ]
    },
    {
        "pillar_topic": "Destination & Experience-Based Jet Travel",
        "cluster_topic": ["Top Island Resorts Only Reachable by Private Jet", "Private Jet and Superyacht Pairing", "Luxury Jet Weekend Getaways", "Wellness Retreats and Private Jet Integration", "Bucket List Destinations by Private Jet"],
        "topics": [
            {
                "is_pillar_topic": True,
                "title": "Destination & Experience-Based Jet Travel",
                "CTA": "Plan your next luxury getaway",
                "keywords": "",
                "intent": "",
                "word_count": "2000–2200"
            },
            {
                "is_pillar_topic": False,
                "title": "Top Island Resorts Only Reachable by Private Jet",
                "CTA": "See top destinations",
                "keywords": "private jet to island resort",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Private Jet and Superyacht Pairing",
                "CTA": "Plan a combined trip",
                "keywords": "private jet and yacht experience",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Luxury Jet Weekend Getaways",
                "CTA": "Browse short-haul escapes",
                "keywords": "luxury jet weekend trip",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Wellness Retreats and Private Jet Integration",
                "CTA": "Book a retreat experience",
                "keywords": "wellness travel private jet",
                "intent": "Informational",
                "word_count": "1000–1200"
            },
            {
                "is_pillar_topic": False,
                "title": "Bucket List Destinations by Private Jet",
                "CTA": "Start planning your dream trip",
                "keywords": "private jet bucket list",
                "intent": "Informational",
                "word_count": "1000–1200"
            }
        ]
    }
]



def query_gpt_model(prompt: str, article: str, api_key: str, base_url: str = "https://api.anthropic.com/v1", 
                   model: str = "claude-sonnet-4-20250514", max_tokens: int = 10240, 
                   temperature: float = 0.0) -> Optional[str]:
  
    url = f"{base_url}/messages"
    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01"
    }
    
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": f"{prompt}\n \n{article}"}
        ],
        "temperature": temperature,
        "max_tokens": max_tokens
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        response_json = response.json()
        time.sleep(30)
        if "content" in response_json and len(response_json["content"]) > 0:
           
            text_content = response_json["content"][0]["text"]
            return text_content
        else:
            print("API返回内容格式异常")
            return None
    except requests.exceptions.RequestException as e:
        print(f"API请求异常: {e}")
        if hasattr(e, 'response') and hasattr(e.response, 'text'):
            print(f"API错误响应: {e.response.text}")
        return None



def query_openai_model(prompt: str, article: str, api_key: str, base_url: str = "https://api.openai.com/v1", 
                       model: str = "gpt-4.1-2025-04-14", max_tokens: int = 10240, 
                       temperature: float = 0.8,json_schema: dict = None) -> Optional[str]:
    
    url = f"{base_url}/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": f"{prompt}\n \n{article}"}
        ],
        "temperature": temperature,
        "max_tokens": max_tokens
    }
    
    if json_schema:
        payload["response_format"] = {
            "type": "json_schema",
            "json_schema": json_schema
        }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        response_json = response.json()
        time.sleep(10)
        if "choices" in response_json and len(response_json["choices"]) > 0:
            text_content = response_json["choices"][0]["message"]["content"]
            return text_content
        else:
            print("API返回内容格式异常")
            return None
    except requests.exceptions.RequestException as e:
        print(f"API请求异常: {e}")
        if hasattr(e, 'response') and hasattr(e.response, 'text'):
            print(f"API错误响应: {e.response.text}")
        return None



def send_research_request(query="defualt"):
    """向本地深度研究服务发送请求"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    output_dir = "./temp_search_result"
    os.makedirs(output_dir, exist_ok=True)  # exist_ok=True 表示目录存在时不报错
    filename = f"{output_dir}/deesearch_report_{timestamp}.txt"
    url = "http://47.237.119.79:8861/api/sse"
  

  
    
    config = {
        "query": query,
        "provider": "openai",
        "thinkingModel": "gpt-4.1-2025-04-14",
        "taskModel": "gpt-4.1-2025-04-14",
        "searchProvider": "tavily",
        "language": "en-US",
        "maxResult": 5,
        "enableCitationImage": False,
        "enableReferences": True
    }
    
    try:
        # 发送请求，启用流式处理
        response = requests.post(url, json=config, stream=True,timeout=(60,6000)) #容忍度高,超时时间要很长保证搜索,
        response.raise_for_status()
        
        print("连接成功，开始接收数据...")
        print("状态码:", response.status_code)
        print("=" * 50)
        final_report = ""
        current_event = None
        last_content = ""
        # 处理流式响应
        for line in response.iter_lines(decode_unicode=True):
            if line.strip():
               
                # print(line)
                if line.startswith('event: '):
                    # 解析事件类型
                    current_event = line[7:].strip()
                    # print(f"\n[事件]: {current_event}")

                elif line.startswith('data: '):
                    # 提取data部分
                    data = line[6:].strip()
                    
                    # 清理末尾的多余字符 )}
                    if data.endswith(')}'):
                        data = data[:-2]

                    if data:
                        try:
                            # 解析JSON数据
                            json_data = json.loads(data)
                            # print(f"\n[数据]: {json_data}")
                            if current_event == "message" and json_data.get("type") == "text":
                                text_content = json_data.get("text", "")
                                if text_content== last_content:
                                    continue
                                else:
                                    final_report += text_content
                                last_content = text_content
                                # print(f"\n[文本内容]: {text_content}")

                                yield text_content


                                


                        except json.JSONDecodeError as e:
                            print(f"\n[JSON解析错误]: {e}")
                            print(f"[原始数据]: {repr(data)}")



        print("\n" + "=" * 50)
        print("数据接收完成")
        print(f"累积文本长度: {len(final_report)} 字符")

        if final_report:
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write(final_report)
            print("报告已保存到 weather_report.txt")

        
    except requests.exceptions.ConnectionError:
        print("[表情] 连接失败: 请确保本地服务已启动 (pnpm dev)")
    except requests.exceptions.HTTPError as e:
        print(f"[表情] HTTP错误: {e}")
        if 'response' in locals():
            print("响应内容:", response.text)
    except requests.exceptions.RequestException as e:
        print(f"[表情] 请求错误: {e}")
    except Exception as e:
        print(f"[表情] 其他错误: {e}")






def search_news(tavily_api_key: str=tavily_key, query: str="", max_results: int = 20, days: int = 3, 
                search_depth: str = "basic", include_answer: bool = True) -> List[Dict[str, Any]]:
    """
    使用Tavily API搜索新闻
    
    Args:
        tavily_api_key: Tavily API密钥
        query: 搜索查询词
        max_results: 最大返回结果数 (默认10)
        days: 搜索时间范围(天) (默认7天)
        search_depth: 搜索深度 "basic" 或 "advanced" (默认basic)
        include_answer: 是否包含AI生成的答案摘要 (默认True)
    
    Returns:
        包含搜索结果的字典列表
    """
    url = "https://api.tavily.com/search"
    
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {tavily_api_key}'
    }
    
    data = {
        "query": query,
        "topic": "general",  # 专门搜索新闻
        "search_depth": search_depth,  # 搜索深度
        "chunks_per_source": 3,  # 每个来源的内容块数
        "max_results": max_results,  # 最大结果数
        "time_range": None,  # 时间范围(null表示使用days参数)
        "days": None,  # 搜索最近N天的新闻
        "include_answer": include_answer,  # 包含AI生成的答案摘要
        "include_raw_content": False,  # 不包含原始HTML内容
        "include_images": False,  # 包含图片
        "include_image_descriptions": False,  # 不包含图片描述
        "include_domains": [],  # 包含的域名列表(空表示不限制)
        "exclude_domains": [],  # 排除的域名列表
        "country": None  # 国家限制(null表示全球)
    }
    
    try:
        print(f"🔍 正在搜索新闻: {query}")
        response = requests.post(url, headers=headers, json=data, timeout=60)
        response.raise_for_status()  # 检查HTTP错误
        
        result = response.json()
        
        # 检查API响应状态
        if 'results' not in result:
            print(f"⚠️ API响应异常: {result}")
            return []
        
        results = result.get("results", [])
        answer = result.get("answer", "")  # AI生成的答案摘要
        
        print(f"✅ 找到 {len(results)} 条新闻结果\n")
        
        
        # 如果包含AI答案摘要，打印出来
        if include_answer and answer:
            print(f"📝 AI摘要: {answer[:]}...")
        
        return answer, results
        
    except requests.exceptions.Timeout:
        print("❌ 请求超时，请检查网络连接")
        return []
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP错误: {e}")
        if hasattr(e.response, 'text'):
            print(f"错误详情: {e.response.text}")
        return []
    except requests.exceptions.RequestException as e:
        print(f"❌ 请求错误: {e}")
        return []
    except Exception as e:
        print(f"❌ 未知错误: {e}")
        return []




def send_research_request(query="defualt"):
    """向本地深度研究服务发送请求"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    output_dir = "./temp_search_result"
    os.makedirs(output_dir, exist_ok=True)  # exist_ok=True 表示目录存在时不报错
    filename = f"{output_dir}/deesearch_report_{timestamp}.txt"
    url = "http://47.237.119.79:8861/api/sse"
  
    
    config = {
        "query": query,
        "provider": "openai",
        "thinkingModel": "gpt-4.1-2025-04-14",
        "taskModel": "gpt-4.1-2025-04-14",
        "searchProvider": "tavily",
        "language": "en-US",
        "maxResult": 5,
        "enableCitationImage": False,
        "enableReferences": True
    }
    
    try:
        # 发送请求，启用流式处理
        response = requests.post(url, json=config, stream=True,timeout=(60,6000)) #容忍度高,超时时间要很长保证搜索,
        response.raise_for_status()
        
        print("连接成功，开始接收数据...")
        print("状态码:", response.status_code)
        print("=" * 50)
        final_report = ""
        current_event = None
        last_content = ""
        # 处理流式响应
        for line in response.iter_lines(decode_unicode=True):
            if line.strip():
               
                # print(line)
                if line.startswith('event: '):
                    # 解析事件类型
                    current_event = line[7:].strip()
                    # print(f"\n[事件]: {current_event}")

                elif line.startswith('data: '):
                    # 提取data部分
                    data = line[6:].strip()
                    
                    # 清理末尾的多余字符 )}
                    if data.endswith(')}'):
                        data = data[:-2]

                    if data:
                        try:
                            # 解析JSON数据
                            json_data = json.loads(data)
                            # print(f"\n[数据]: {json_data}")
                            if current_event == "message" and json_data.get("type") == "text":
                                text_content = json_data.get("text", "")
                                if text_content== last_content:
                                    continue
                                else:
                                    final_report += text_content
                                last_content = text_content
                                # print(f"\n[文本内容]: {text_content}")

                                yield text_content


                                


                        except json.JSONDecodeError as e:
                            print(f"\n[JSON解析错误]: {e}")
                            print(f"[原始数据]: {repr(data)}")



        print("\n" + "=" * 50)
        print("数据接收完成")
        print(f"累积文本长度: {len(final_report)} 字符")

        if final_report:
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write(final_report)
            print(f"报告已保存到 {query}.txt")

        
    except requests.exceptions.ConnectionError:
        print("[表情] 连接失败: 请确保本地服务已启动 (pnpm dev)")
    except requests.exceptions.HTTPError as e:
        print(f"[表情] HTTP错误: {e}")
        if 'response' in locals():
            print("响应内容:", response.text)
    except requests.exceptions.RequestException as e:
        print(f"[表情] 请求错误: {e}")
    except Exception as e:
        print(f"[表情] 其他错误: {e}")




def extract_svg_from_text(text):
    """
    从文本中提取SVG代码
    
    Args:
        text (str): 包含SVG代码的文本
    
    Returns:
        list: 提取到的SVG代码列表
    """
    svg_codes = []
    
    # 匹配 ```svg 代码块
    pattern1 = r'```svg\s*(.*?)\s*```'
    matches1 = re.findall(pattern1, text, re.DOTALL | re.IGNORECASE)
    
    # 匹配 <svg...> 标签（包括HTML实体编码的）
    pattern2 = r'<svg.*?</svg>'
    matches2 = re.findall(pattern2, text, re.DOTALL | re.IGNORECASE)
    
    # 匹配HTML实体编码的SVG
    pattern3 = r'&lt;svg.*?&lt;/svg&gt;'
    matches3 = re.findall(pattern3, text, re.DOTALL | re.IGNORECASE)
    
    # 处理所有匹配结果
    all_matches = matches1 + matches2 + matches3
    
    for match in all_matches:
        if match.strip():
            # HTML实体解码
            decoded_svg = html.unescape(match.strip())
            svg_codes.append(decoded_svg)
    
    # 简单去重
    return list(dict.fromkeys(svg_codes))


def extract_final_report(content):
    """提取 <final-report> 和 </final-report> 之间的内容"""
    start_tag = "<final-report>"
    end_tag = "</final-report>"
    
    start_index = content.find(start_tag)
    if start_index == -1:
        print("没有找到 <final-report> 标签")
        return content  # 如果没有找到标签，返回原内容
    
    end_index = content.find(end_tag, start_index)
    if end_index == -1:
        print("没有找到 </final-report> 标签")
        return content  # 如果没有找到结束标签，返回原内容
    
    # 提取标签之间的内容
    start_index += len(start_tag)
    final_report = content[start_index:end_index].strip()
    
    return final_report

if __name__ == "__main__":
    answer,news_results=search_news(query=f"Search for diversity news releated to private jet (or business charter) about:The Ultimate Guide to Private Jet Charter Services Please find relevant  articles, expert opinions, and background information.")
    print(news_results)
