import re
import logging
import aiohttp


class PostupashkinParser:

    async def parse(
            self,
            url: str,
            applicant_id: str,
    ):
        headers = {
            'User-Agent': (
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                'AppleWebKit/537.36 (KHTML, like Gecko) '
                'Chrome/120.0.0.0 Safari/537.36'
            )
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers, timeout=15) as response:
                    if response.status != 200:
                        logging.error(
                            f"Ошибка загрузки {url}: статус {response.status}"
                        )
                        return None
                    html = await response.text()
        except Exception as e:
            logging.error(f"Исключение при загрузке {url}: {e}")
            return None

        # Extract title
        title_match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
        if title_match:
            title = title_match.group(1).strip()
        else:
            title = "Конкурсный список"

        # Clean title to extract direction and university
        title_clean = re.sub(r"\s*\|\s*Поступашкин.*$", "", title, flags=re.IGNORECASE).strip()
        title_clean = re.sub(r"^Конкурсный список\s+", "", title_clean, flags=re.IGNORECASE).strip()

        parts = re.split(r"\s+[-—–]\s+", title_clean)
        if len(parts) >= 2:
            direction = parts[0].strip()
            univ_part = parts[1].strip()
            univ_subparts = univ_part.split(",")
            university = univ_subparts[0].strip()
        else:
            direction = "Не определено"
            university = "Не определён"

        # Find position
        pos = html.find(applicant_id)
        position = None
        if pos != -1:
            tr_start = html.rfind("<tr", 0, pos)
            if tr_start != -1:
                tr_tag_end = html.find(">", tr_start)
                tr_tag = html[tr_start:tr_tag_end+1]
                
                # Try data-place attribute
                place_match = re.search(r'data-place="(\d+)"', tr_tag)
                if place_match:
                    position = int(place_match.group(1))
                else:
                    # Fallback to class="pnum"
                    tr_content = html[tr_start:pos]
                    pnum_match = re.search(r'class="pnum">(\d+)</span>', tr_content)
                    if pnum_match:
                        position = int(pnum_match.group(1))

        return {
            "university": university,
            "direction": direction,
            "position": position,
        }