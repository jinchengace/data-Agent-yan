from typing import Any, Literal

from pydantic import BaseModel, Field


# 页面上点击某个同步qdrant按钮，后台同步后，返回同步的结果
class SchemaSyncResponse(BaseModel):
    tables: int#表的数量
    collection: str#qdrant的集合的名字

# 存放用户的问题或者AI的回答
class HistoryItem(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(max_length=4000)

# 查询时传递给fastapi接口的实体
class QueryRequest(BaseModel):
    question: str = Field(
        min_length=2,
        max_length=2000,
    )
    history:list[HistoryItem]=Field(
        default_factory=list,
        max_length=10,
    )
    force_refresh: bool = False

class ChartSpec(BaseModel):
    type: Literal["kpi", "bar", "line", "pie", "table"]
    title: str  # 存放这个图表的标题
    option: dict[str, Any] = Field(default_factory=dict) # 存放图表的样式

# 接口查询完之后，返回给前端的实体
class QueryResponse(BaseModel):
    question: str
    answer: str
    sql: str
    success: bool
    columns: list[str] = Field(default_factory=list)
    rows: list[list[Any]] = Field(default_factory=list)
    row_count: int = 0
    duration_ms: int = 0
    error: str | None = None
    chart: ChartSpec | None = None

class QueryHistoryRecord(BaseModel):
    id: int
    question: str
    sql: str
    duration_ms: int
    created_at: str
    chart_type: str


class DashboardCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)
    definition: dict[str, Any] = Field(default_factory=dict)


class Dashboard(BaseModel):
    id: str
    name: str
    description: str
    definition: dict[str, Any]
    created_at: str
    updated_at: str

