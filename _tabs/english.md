---
title: English
icon: fas fa-globe
order: 0
lang: en
---

Posts I have written in English. The rest of this blog is in Korean.

{% assign posts = site.posts | where: 'lang', 'en' %}
{% for post in posts %}
### [{{ post.title }}]({{ post.url | relative_url }})
{: data-toc-skip='' .mt-4 .mb-0 }

{{ post.description }}

{{ post.date | date: "%b %-d, %Y" }}
{: .text-muted .small }

{% endfor %}
