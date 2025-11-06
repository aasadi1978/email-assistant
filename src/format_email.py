from src.system_message import AI_DISCLAIMER, SIGNATURE


def format_for_outlook(body_html: str) -> str:
    """
    Wrap LLM-generated HTML in Outlook-friendly, compact spacing.
    """

    body_html = body_html.replace("html```", "").replace("```", "")
    outlook_html = f"""
    <div style="font-family:'FedEx Sans', Calibri, sans-serif; font-size:11pt; color:#000;
                line-height:1.25; mso-line-height-rule:exactly;">
        <style>
            body, div, p, ul, li {{
                font-family:'FedEx Sans', Calibri, sans-serif;
                font-size:11pt;
                color:#000;
                line-height:1.25;
                margin:0;
                padding:0;
                mso-line-height-rule:exactly;
            }}
            ul, ol {{
                margin: 4px 0 4px 18px;
                padding-left: 18px;
            }}
            li {{
                margin: 2px 0;
                line-height:1.25;
            }}
            strong {{
                color:#4D148C;
                font-weight:bold;
            }}
        </style>

        {body_html}
        <br><br>{SIGNATURE}<br>{AI_DISCLAIMER}
    </div>
    """
    return outlook_html