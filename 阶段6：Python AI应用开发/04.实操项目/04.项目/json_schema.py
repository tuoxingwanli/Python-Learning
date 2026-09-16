from pydantic import BaseModel, Field

class CitationAnswer(BaseModel):
    answer: str = Field(min_length=1, max_length=8)
    insufficient_context:bool

def parse_answer(client: OpenAI, prompt: str) -> CitationAnswer:
    response = client.responses.parse(
        model=os.environ["OPENAI_MODEL"],
        input=prompt,
        text_format=CitationAnswer,
        store=False,
    )
    if response.output_parse is None:
        raise RuntimeError("模型拒绝、截断或未产生合约输出")
    return response.output_parsed