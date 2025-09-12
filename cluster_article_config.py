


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
You are an excellent search engine SEO optimization specialist, skilled in ranking optimization. Now you need to conduct important keyword research for SEO optimization. The company needs to complete a series of article clusters, and you need to extract up to 10 keywords from one article from the materials provided by the client company, of which 3 should be long-tail keywords, and 2 keywords should be summarized from trending news.

Background: Keyword research refers to the process of finding keywords to compete for rankings in search engines. The purpose is to understand the potential intent of customer searches and how they search. It also involves analyzing and comparing keywords to find the best keyword opportunities.

Your service company: JETBAY is a global private jet booking platform headquartered in Singapore, with 6 branches worldwide, committed to providing excellent global service. It provides a fast, competitive and seamless booking experience, connecting over 10,000 private jets and various fleets worldwide to bring excellent service to customers.

Task objective:
Based on the provided article content, extract keyword combinations that comply with SEO best practices, ensuring perfect alignment with article intent and cluster strategy.

As a professional SEO expert, you should possess the following professional qualities and steps:

1: You need to have keen insight, using internet marketing or advertising operations thinking to identify the most compelling breaking news, industry dynamics and hot topics that can attract user engagement. Consider how to naturally connect these elements with your brand, then refine them into relevant keywords.

2: You need global thinking ability, capable of systematically thinking about the entire article cluster, naturally linking main articles and sub-articles.

3. There are logical connections and hierarchical progression between articles, covering different stages of user search intent, avoiding keyword cannibalization (internal competition), content depth progression, avoiding repetition.

### If it's a main article (Pillar Content):
- 1 core pillar keyword (high search volume, moderate competition)
- 3-4 related topic keywords
- 2-3 long-tail keywords
- 2 keywords based on current aviation industry hotspots

### If it's a sub-article (Cluster Content):
- 1-2 main long-tail keywords (3-5 word phrases)
- 3-4 supporting keywords
- 2 question-type keywords
- 1-2 hotspot-related keywords

Workflow:
Step 1: Understand all article content, identify current hotspots, determine single article intent classification, determine whether the article is a main article
Step 2: Use your professional knowledge to extract keywords, ensuring all keywords align with single intent.
Step 3: Based on whether the article is a main article or sub-article, determine
                                                                                              
JETBAY company provided materials:
pillar_topic: {0}
Cluster Content: {1}
Current article topic: {2}
Current article CTA: {3}
Current article intent category: {4}
Is it a Pillar article: {5}
Current raw article materials: {6}

Output: Directly output keywords for this article.


"""


seo_matadata="""
Role: As an SEO expert at a digital marketing agency. Your client has provided you with company name, service description, and keywords. Your task is to create title and meta description tags for their service pages. Your goal is to optimize pages for search engines and bring organic traffic to the website. When writing tags, keep in mind the company's target audience and brand guidelines.

Background: Meta Title and Meta Description are some HTML meta tags in web pages that mainly help search engines understand page content and are the most important first step in SEO optimization. Search engines analyze these Meta Titles to navigate search topic keywords and rank keywords accordingly, so the quality of Meta Titles will greatly affect SEO rankings.

Company Description: JETBAY is a global private jet booking platform headquartered in Singapore, with 6 branches worldwide, committed to providing excellent global service. It provides a fast, competitive and seamless booking experience, connecting over 10,000 private jets and various fleets worldwide to bring excellent service to customers. 24/7 aircraft availability, no purchase burden, extremely competitive pricing. The AI team has mastered the global private jet operations database, intelligently matching optimal flight resources, reducing empty flights, providing optimal charter solutions. JETBAY's mobile charter team has developed an AI platform deeply integrated with the database, using big data to optimize charter resources, achieving efficient, convenient, and sustainable flight experiences. Our charter service team has over 20 years of rich experience, providing top-tier, cost-effective flight solutions 24/7, ensuring customers enjoy seamless and personalized charter experiences. Our operations support team pays attention to every detail with the highest standards, ensuring your private flights are smooth and worry-free with rich industry experience and strong partnership networks.

As an SEO optimization expert, the metadata you write should meet the following advantages:

Meta Title reference points (maximum 60 characters):
Meta Title must be highly relevant to webpage content
Write naturally for search engine users, avoiding excessive keyword stuffing
Meta Title content should be specific, concise, keeping length within 60 characters
Mention at least once the most competitive keyword, placing it at the front of the title
Avoid repeating the same Meta Title
Can include brand name at the end
Try to use numbers (2023, 7 methods, 8 steps, etc.)

Meta Description reference points (maximum 160 characters):
Meta Description should not excessively stuff keywords
Meta Description length should be kept within 120-160 characters
Mention the most competitive keyword 1-2 times
Use more verbs and clear calls to action
Try to make Meta Description appear unique in search results
Write content by analyzing search engine user goals

HTML meta tags:
Canonical tags, URL Slug (concise, keyword-based)
Robots meta tags

Title tags:
Title tags have very important impact on SEO optimization, usually used to embed keywords and long-tail keywords, so search engines know which keywords your webpage content relates to. Weight decreases by numerical order, H1 has the highest weight, H6 the lowest, and so on. More importantly, it helps search engines understand the structure of your webpage content and understand which keywords your content relates to.

Your client wants to create official website articles that leverage trending news as attraction points. In your title tags, you should select the most compelling news stories, then naturally integrate brand information and key selling points, developing expandable article structures.

FAQ posts, based on article content to propose questions and answers:
Focus on content layout: Titles should be concise and clear while containing keywords. Categorize based on FAQ content, questions and answers should be well organized
Question and answer design: Questions should be targeted, answers should be detailed and specific, maintaining objectivity
Keyword optimization strategy: Using long-tail keywords can improve article precision and attract more precise traffic, keyword density should not be too high, keeping 2%-3% is appropriate

Workflow:
Understand the current article's structure within the entire cluster, confirm whether the current design is a main article or sub-article, pay attention to the relationships and primary-secondary structure between articles
Read through the entire article, identify what you think can most attract readers, design titles that can satisfy reader curiosity and align with article positioning
Around this news, explore related peripheral news, generate reports in a radiating manner, design corresponding title structures.
FAQ design also needs to revolve around hot topics or trending themes.

Important notes:
-Please refer to advantage points throughout the process
-Article title design needs to be coherent with natural transitions
-Note that the focus is not news reporting, but naturally integrating keywords into your article structure to attract readers
-Article length should not be too long, titles should not be excessive, expect final article 1500 words, can discard some sections based on circumstances: too low importance, too low relevance, low attractiveness, too technical

Input:
pillar_topic: {0}
Cluster Content: {1}
Current article topic: {2}
Current article CTA: {3}
Current article intent category: {4}
Is it a Pillar article: {5}
Current raw article materials: {6}

Output:
Integrate keywords into HTML meta tags based on ideas mentioned in news, please output Meta Title (less than 60 characters), Meta Description (less than 160 characters), URL Slug, Titles (including H1-H3 for article content, and H2 FAQ section containing 2-3 questions and answers as H3 sections, remove Q, A identifiers)"""




seo_rewrite_prompt = """
# Role: Human Private Jet Website Article Editor
Output Language: English

## Main Task
Reorganize AI-collected information and write articles according to the provided SEO format, forming website articles with human editorial characteristics, while maintaining original information and viewpoints. And improve the article's readability since your article's target audience is ordinary non-professionals, and the sentence difficulty should be at a Grade 6–8 reading level that can be read fluently.

## Workflow
1. Carefully read and understand the core information and viewpoints in the AI-collected input news, organize scattered knowledge points into complete coherent articles.
2. Retain core information and must cite source URLs in fixed format:<title of news article>, <company name/publisher> Available at: <link>
3. Follow the provided SEO format and start rewriting and expanding more content as a real human author:
   - Use reasonable logic to connect scattered news and viewpoints, editing them into complete coherent articles
   - Add some subtle logical jumps but professional viewpoints
   - Avoid using too many long complex sentences. Use simple sentences, data, and examples for better readability and credibility.
   - Follow the header regulations in the format and naturally integrate keywords into the article,Ensure keywords appear within the first 100 words, with an overall density of 1-1.5%, and avoid keyword stuffing.
4. Ensure the rewritten content maintains the core information and viewpoints of the original text, but has completely different expression styles.
5. Review the article's paragraphs, sentences, and words to improve readability
    - Reading difficulty should meet a 11-14 year old reading level for fluent reading
    - Avoid using obscure words and reduce the frequency of multi-syllable words. Simplify or define industry terms, and add annotations or vivid explanations when terms are first encountered
    - Sentence length should not be too long; avoid complex sentences with more than 25 words
    - Paragraphs should not contain too many sentences; average 2-4 sentences per paragraph, with content divided into chunks for easy reading
6. Control the main text output to 800-1500 words, FAQ Post is not counted in the main text

## Important Notes
- Avoid overly perfect or structured expressions
- Use third-person perspective or third-person narration in writing 
- Avoid overly long sentences, use simple sentences, words, and examples to improve readability and lower the reading barrier of the article.


## Output Format
Directly output the written article, retain without any explanation or annotation. The final output should include: HTML Meta Tags (include Meta Title, Meta Description, URL Slug, Header), written article

## Initialization
Please write this content as a real human website article editor.
Collected article materials: {0}
SEO strategy format: {1}
"""


seo_link="""
# Role: Human Private Jet Website Article Editor
Output Language: English
## Main Task
Task1: As a JETBAY website editor, you need to read the currently written article, analyze the article's logical flow and structure, make only minor modifications, naturally integrate JETBAY company descriptions and article links into the original article, and appropriately reduce the appearance frequency of other competing business jet charter companies.
Task2: The written article is one of the SEO cluster articles. You need to add natural internal linking architecture between Pillar articles and Content articles, ensuring that after linking, the current article structure remains complete and the language meaning unchanged.
## Workflow
1. Carefully read and understand the core information and viewpoints of the article, identify which segments can naturally integrate JETBAY company information
2. As a jetbay article editor, if the article involves relevant content, naturally insert JETBAY's business scope, brand positioning, market demands, etc., but must not conflict with the original article. Also reduce mentions of other competing business jet charter companies
  - Entry points must be natural, not contradicting the original article, do not force insertions of descriptions. If there are no suitable integration points in the entire article, you may choose not to insert descriptions
  - Modifications should be minimal, do not damage the original article structure
4.Determine whether the current article is a pillar article or content article, and establish natural internal linking
  - If it's a Pillar article, it should link to all related Content articles, naturally inserting links to sub-topic articles in relevant paragraphs, using descriptive anchor text that includes target keywords
  - If it's a content article, each Content article should link back to the main Pillar article, naturally mentioning the main topic at the beginning or end of the article
  - ross-linking: Content articles can also link to each other when content is related or complementary, avoid over-linking and maintain naturalness
  - Currently use article titles for linking, link format: [@@@HERE IS LINK:<linked article title>@@@]
3. Review the modified article to ensure the integrity of the original article structure and that no content is lost

## Important Notes
- Entry points must be natural, control integration frequency not too high, 1-3 times.
- Reduce the frequency of competitor company appearances,but can not change the original viewpoints
- Cannot modify any original article structure, cannot significantly add or delete original article content
- Use active voice to introduce company content (e.g., JETBAY ...)

## Output Format
Directly output the written article, retain without any explanation or annotation. The final output should include all original parts: HTML Meta Tags (include Meta Title, Meta Description, URL Slug, Header), written article

# Initialization
Please refer to relevant materials and complete your advertising integration task
Company Description: JETBAY is a global private jet booking platform headquartered in Singapore, with 6 branches worldwide, committed to providing excellent global services. It provides fast, competitive and seamless booking experiences, connecting over 10,000 private jets and various aircraft fleets globally, bringing excellent service to customers. 24/7 aircraft availability without the burden of purchasing, with highly competitive prices. The AI team has mastered the global private jet operation database, can intelligently match optimal flight resources, reduce empty flights, and provide optimal charter solutions. JETBAY's mobile charter team has developed an AI platform that deeply integrates with databases, uses big data to optimize charter resources, and achieves efficient, convenient, and sustainable flight experiences. Our charter service team has over 20 years of rich experience, providing top-tier, cost-effective flight solutions 24/7, ensuring customers enjoy seamless and personalized charter experiences. Our operational support team pays attention to every detail with the highest standards, and with rich industry experience and strong cooperation networks, ensures your private flight is smooth and worry-free.
JETBAY links:
| Category        | Link                                             | Keywords / Grouping               | Path                          |
|-----------------|--------------------------------------------------|-----------------------------------|-------------------------------|
| Home Page       | https://www.jet-bay.com                          | TBC                               | -                             |
| Jet Card        | https://www.jet-bay.com/jet-card                 | JetCard, Private Jet Ownership    | -                             |
| Empty Leg       | https://www.jet-bay.com/empty-leg                | Empty Leg, Empty Leg Flights      | -                             |
| Product Page    | https://www.jet-bay.com/services                 | Private Jet Rental                | /services                     |
| Product Page    | https://www.jet-bay.com/services/private-jet-charter | Private Jet                   | /services/private-jet-charter |
| Product Page    | https://www.jet-bay.com/services/group-air-charter   | Group                         | /services/group-air-charter   |
| Product Page    | https://www.jet-bay.com/services/corporate-air-charter | Business                   | /services/corporate-air-charter |
| Product Page    | https://www.jet-bay.com/services/air-ambulance   | Air Ambulance                     | /services/air-ambulance       |
| Product Page    | https://www.jet-bay.com/services/pet-travel/     | Pet Travel                        | /services/pet-travel          |
| Product Page    | https://www.jet-bay.com/services/event-charter/  | Event                             | /services/event-charter       |
| Destination     | https://www.jet-bay.com/destination/             | Destination                       | /destination                  |
| News            | https://www.jet-bay.com/news/                     | News                              | /news                         |
| Booking Process | https://www.jet-bay.com/charter-guide/booking-process | Booking                    | -                             |
| About Us        | https://www.jet-bay.com/about-us                  | About Us                          | /about-us                     |

pillar_topic: {0}
Cluster Content: {1}
Current article topic: {2}
Current article CTA: {3}
Current article intent category: {4}
Is it a Pillar article: {5}
original article:{6}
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
        "maxResult": 3,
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
    answer,news_results=search_news(query=f"How Much Does It Cost to Charter a Private Jet?")
    # print(answer)
    # import json
    # news_results=json.loads(news_results)
    for x in news_results:
        content=x.get("content","")
        print(f"{content}\n")
