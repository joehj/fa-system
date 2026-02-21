import { useState, useEffect } from 'react';
import { useRouter } from 'next/router';
import { Table, Button, Space, Tag, Card, Select, message, Spin } from 'antd';
import { ThunderboltOutlined, CheckCircleOutlined } from '@ant-design/icons';
import MainLayout from '@/components/Layout';
import { projectAPI, matchAPI } from '@/api';

const { Option } = Select;

export default function MatchesPage() {
  const router = useRouter();
  const [projects, setProjects] = useState([]);
  const [selectedProject, setSelectedProject] = useState<number | null>(null);
  const [matchResults, setMatchResults] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [matching, setMatching] = useState(false);

  useEffect(() => {
    loadProjects();
  }, []);

  const loadProjects = async () => {
    setLoading(true);
    try {
      const response = await projectAPI.getList({ page_size: 100 });
      if (response.data.code === 200) {
        setProjects(response.data.data);
      }
    } catch (error) {
      message.error('加载项目失败');
    } finally {
      setLoading(false);
    }
  };

  const handleMatch = async () => {
    if (!selectedProject) {
      message.warning('请选择项目');
      return;
    }
    
    setMatching(true);
    try {
      const response = await matchAPI.matchProject(selectedProject);
      if (response.data.code === 200) {
        setMatchResults(response.data.data.list || []);
        message.success(`匹配完成，找到 ${response.data.data.total} 个推荐投资人`);
      }
    } catch (error: any) {
      message.error(error.response?.data?.detail || '匹配失败');
    } finally {
      setMatching(false);
    }
  };

  const getScoreColor = (score: number) => {
    if (score >= 70) return '#10B981';
    if (score >= 40) return '#F59E0B';
    return '#EF4444';
  };

  const getLevelTag = (level: string) => {
    const colors: any = { high: 'green', medium: 'orange', low: 'red' };
    const labels: any = { high: '高', medium: '中', low: '低' };
    return <Tag color={colors[level]}>{labels[level]}</Tag>;
  };

  const columns = [
    {
      title: '匹配分数',
      key: 'score',
      width: 100,
      render: (_: any, record: any) => (
        <div style={{ textAlign: 'center' }}>
          <div style={{ fontSize: 24, fontWeight: 'bold', color: getScoreColor(record.match_score) }}>
            {record.match_score}
          </div>
          {getLevelTag(record.match_level)}
        </div>
      ),
    },
    {
      title: '投资人',
      dataIndex: 'investor_name',
      key: 'investor_name',
    },
    {
      title: '类型',
      dataIndex: 'investor_type',
      key: 'investor_type',
      render: (type: string) => type?.toUpperCase() || '-',
    },
    {
      title: '关键匹配',
      dataIndex: 'key_matches',
      key: 'key_matches',
      render: (matches: string[]) => (
        <Space wrap>
          {matches?.map((m: string, i: number) => (
            <Tag key={i} color="blue">{m}</Tag>
          ))}
        </Space>
      ),
    },
    {
      title: '推荐理由',
      dataIndex: 'reason',
      key: 'reason',
      ellipsis: true,
    },
    {
      title: '联系人',
      key: 'contact',
      render: (_: any, record: any) => (
        record.primary_contact ? (
          <div>
            <div>{record.primary_contact.name}</div>
            <div style={{ color: '#888' }}>{record.primary_contact.phone}</div>
          </div>
        ) : '-'
      ),
    },
  ];

  return (
    <MainLayout>
      <Card title="智能匹配" style={{ marginBottom: 24 }}>
        <div style={{ display: 'flex', gap: 16, alignItems: 'center' }}>
          <span>选择项目：</span>
          <Select
            style={{ width: 300 }}
            placeholder="请选择项目"
            value={selectedProject}
            onChange={setSelectedProject}
            loading={loading}
          >
            {projects.map(p => (
              <Option key={p.id} value={p.id}>
                {p.short_name} - {p.company_name}
              </Option>
            ))}
          </Select>
          <Button 
            type="primary" 
            icon={<ThunderboltOutlined />} 
            onClick={handleMatch}
            loading={matching}
          >
            开始匹配
          </Button>
        </div>
      </Card>

      {matching && (
        <div style={{ textAlign: 'center', padding: 48 }}>
          <Spin size="large" />
          <div style={{ marginTop: 16 }}>正在匹配中...</div>
        </div>
      )}

      {!matching && matchResults.length > 0 && (
        <Card title={`匹配结果 (${matchResults.length}个)`}>
          <Table
            columns={columns}
            dataSource={matchResults}
            rowKey="investor_id"
            pagination={false}
          />
        </Card>
      )}
    </MainLayout>
  );
}
