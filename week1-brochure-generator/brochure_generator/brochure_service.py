# brochure_generator/brochure_service.py
import json
from .scraper import fetch_website_contents, fetch_website_links
from .llm_client import openai_chat   # we'll define this helper
from .config import MODEL_LINKS, MODEL_BROCHURE

link_system_prompt = """
You are provided with a list of links found on a webpage.
You are able to decide which of the links would be most relevant to include in a brochure about the company,
such as links to an About page, or a Company page, or Careers/Jobs pages.
You should respond in JSON as in this example:

{
    "links": [
        {"type": "about page", "url": "https://full.url/goes/here/about"},
        {"type": "careers page", "url": "https://another.full.url/careers"}
    ]
}
"""

brochure_system_prompt = """
You are an assistant that analyzes the contents of several relevant pages from a company website
and creates a short brochure about the company for prospective customers, investors and recruits.
Respond in markdown without code blocks.
Include details of company culture, customers and careers/jobs if you have the information.
"""


def get_links_user_prompt(url: str) -> str:
    links = fetch_website_links(url)
    user_prompt = f"""
    Here is the list of links on the website {url} -
    Please decide which of these are relevant web links for a brochure about the company, 
    respond with the full https URL in JSON format.
    Do not include Terms of Service, Privacy, email links.

    Links (some might be relative links):

    """ + "\n".join(links)
    return user_prompt


def select_relevant_links(url: str) -> dict:
    result = openai_chat(
        model=MODEL_LINKS,
        system_prompt=link_system_prompt,
        user_prompt=get_links_user_prompt(url),
        response_format={"type": "json_object"},
    )
    links = json.loads(result)
    return links


def fetch_page_and_all_relevant_links(url: str) -> str:
    contents = fetch_website_contents(url)
    relevant_links = select_relevant_links(url)
    result = f"## Landing Page:\n\n{contents}\n## Relevant Links:\n"
    for link in relevant_links["links"]:
        result += f"\n\n### Link: {link['type']}\n"
        result += fetch_website_contents(link["url"])
    return result


def get_brochure_user_prompt(company_name: str, url: str) -> str:
    user_prompt = f"""
    You are looking at a company called: {company_name}
    Here are the contents of its landing page and other relevant pages;
    use this information to build a short brochure of the company in markdown without code blocks.\n\n
    """
    user_prompt += fetch_page_and_all_relevant_links(url)
    user_prompt = user_prompt[:5000]
    return user_prompt


def generate_brochure(company_name: str, url: str) -> str:
    """Synchronous helper used by FastAPI, CLI, etc."""
    content = openai_chat(
        model=MODEL_BROCHURE,
        system_prompt=brochure_system_prompt,
        user_prompt=get_brochure_user_prompt(company_name, url),
        stream=False,
    )
    return content
