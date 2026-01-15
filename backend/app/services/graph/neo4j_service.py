"""
Neo4j图数据库服务
提供基于Neo4j的图数据库操作功能
"""
from neo4j import GraphDatabase
from typing import Dict, Any, List
from config.settings import settings


class Neo4jService:
    """
    Neo4j图数据库服务类
    封装Neo4j图数据库的操作，提供节点创建、关系创建和查询功能
    """
    
    def __init__(self):
        """
        初始化Neo4j服务
        创建Neo4j驱动实例并连接到图数据库
        """
        self.uri = settings.NEO4J_URI
        self.username = settings.NEO4J_USER
        self.password = settings.NEO4J_PASSWORD
        self.driver = self._get_driver()
    
    def _get_driver(self):
        """
        获取Neo4j驱动实例
        创建并返回Neo4j驱动实例
        
        Returns:
            GraphDatabase.driver: Neo4j驱动实例
        """
        # 创建Neo4j驱动实例
        driver = GraphDatabase.driver(
            self.uri,
            auth=(self.username, self.password)
        )
        # 验证连接
        with driver.session() as session:
            session.run("RETURN 1")
        return driver
    
    def create_node(self, label: str, properties: Dict[str, Any]) -> Dict[str, Any]:
        """
        创建节点
        在图数据库中创建新节点
        
        Args:
            label: 节点标签
            properties: 节点属性字典
            
        Returns:
            Dict[str, Any]: 创建的节点信息
        """
        # 构建Cypher查询
        query = f"CREATE (n:{label} $properties) RETURN n"
        
        # 执行查询
        with self.driver.session() as session:
            result = session.run(query, properties=properties)
            record = result.single()
            
            if record:
                node = record["n"]
                return {
                    "id": node.id,
                    "label": label,
                    "properties": dict(node.items())
                }
            return {}
    
    def create_relationship(
        self,
        start_id: int,
        end_id: int,
        relationship_type: str,
        properties: Dict[str, Any] = {}
    ) -> Dict[str, Any]:
        """
        创建关系
        在图数据库中创建节点间的关系
        
        Args:
            start_id: 起始节点ID
            end_id: 结束节点ID
            relationship_type: 关系类型
            properties: 关系属性字典
            
        Returns:
            Dict[str, Any]: 创建的关系信息
        """
        # 构建Cypher查询
        query = (
            "MATCH (a), (b) "
            "WHERE id(a) = $start_id AND id(b) = $end_id "
            f"CREATE (a)-[r:{relationship_type} $properties]->(b) "
            "RETURN r"
        )
        
        # 执行查询
        with self.driver.session() as session:
            result = session.run(
                query,
                start_id=start_id,
                end_id=end_id,
                properties=properties
            )
            record = result.single()
            
            if record:
                relationship = record["r"]
                return {
                    "id": relationship.id,
                    "type": relationship_type,
                    "properties": dict(relationship.items())
                }
            return {}
    
    def execute_query(
        self,
        query: str,
        parameters: Dict[str, Any] = {}
    ) -> List[Dict[str, Any]]:
        """
        执行Cypher查询
        在图数据库中执行自定义的Cypher查询
        
        Args:
            query: Cypher查询语句
            parameters: 查询参数字典
            
        Returns:
            List[Dict[str, Any]]: 查询结果列表
        """
        # 执行查询
        with self.driver.session() as session:
            result = session.run(query, parameters)
            records = list(result)
            
            # 处理结果
            results = []
            for record in records:
                record_dict = {}
                for key, value in record.items():
                    if hasattr(value, "items"):
                        # 处理节点或关系
                        record_dict[key] = dict(value.items())
                    else:
                        record_dict[key] = value
                results.append(record_dict)
            
            return results
    
    def get_related_nodes(
        self,
        node_id: int,
        relationship_type: str = None
    ) -> List[Dict[str, Any]]:
        """
        获取相关节点
        查询与指定节点相关的其他节点
        
        Args:
            node_id: 节点ID
            relationship_type: 关系类型，默认None表示所有类型
            
        Returns:
            List[Dict[str, Any]]: 相关节点列表
        """
        # 构建Cypher查询
        if relationship_type:
            query = (
                "MATCH (a)-[r:{relationship_type}]->(b) "
                "WHERE id(a) = $node_id "
                "RETURN b, type(r)"
            )
        else:
            query = (
                "MATCH (a)-[r]->(b) "
                "WHERE id(a) = $node_id "
                "RETURN b, type(r)"
            )
        
        # 执行查询
        with self.driver.session() as session:
            result = session.run(
                query,
                node_id=node_id,
                relationship_type=relationship_type
            )
            records = list(result)
            
            # 处理结果
            related_nodes = []
            for record in records:
                node = record["b"]
                rel_type = record["type(r)"]
                related_nodes.append({
                    "id": node.id,
                    "labels": list(node.labels),
                    "properties": dict(node.items()),
                    "relationship_type": rel_type
                })
            
            return related_nodes
    
    def close(self):
        """
        关闭Neo4j驱动
        释放数据库连接资源
        """
        if self.driver:
            self.driver.close()