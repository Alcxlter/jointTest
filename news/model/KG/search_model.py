'''知识库的实体检索模型类'''
from typing import Tuple, Optional, List,Dict
from model.model_base import Modelbase
from model.model_base import ModelStatus

import ahocorasick as pyahocorasick
from config.config import Config
from model.KG.data_utils import NodeEntities

class EntitySearcher(Modelbase):

    def __init__(self, *args, **krgs):
        super().__init__(*args, **krgs)
        self._node_entities = NodeEntities()
        self._search_key = Config.get_instance().get_with_nested_params("model", "graph-entity", "search-key")
        self.build()

    def build(self, *args, **kwargs):
        self._model_status = ModelStatus.BUILDING

        try:
            self._build_model()
        except Exception as e:
            self._model_status = ModelStatus.FAILED
            return

        self._model_status = ModelStatus.READY

    def _build_model(self, *args, **kwargs):
        automaton = pyahocorasick.Automaton()

        # 在这里的self._node_entities 包含图数据库的节点信息
        for i, entity in enumerate(self._node_entities()):
            # 向自动机中添加“实体检索关键词”和“实体完整信息”
            # (i, entity)：是该关键词对应的“附加数据”（匹配到关键词时会返回，i 是索引，entity 是节点完整字典）
            automaton.add_word(entity[self._search_key], (i, entity))

        automaton.make_automaton()  # 构建自动机
        self._model = automaton  # 将自动机模型保存到实例变量中

    def search(self, query: str) -> Tuple[Optional[List[Dict]]]:

        results = []
        for end_index, (insert_order, original_value) in self._model.iter(query):
            results.append(original_value)

        return results


INSTANCE = EntitySearcher()
