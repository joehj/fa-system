import { useEffect, useState } from 'react';
import { Row, Col, Card, Statistic } from 'antd';
import { ProjectOutlined, TeamOutlined, ThunderboltOutlined, StarOutlined } from '@ant-design/icons';
import MainLayout from '@/components/Layout';
import { projectAPI, investorAPI, matchAPI } from '@/api';

export default function HomePage() {
  const [stats, setStats] = useState({ projects: 0, investors: 0, matches: 0, favorites: 0 });

  useEffect(() => {
    loadStats();
  }, []);

  const loadStats = async () => {
    try {
      const [projRes, invRes, matchRes] = await Promise.all([
        projectAPI.getList({ page_size: 1 }),
        investorAPI.getList({ page_size: 1 }),
        matchAPI.getList({ page_size: 1 }),
      ]);
      
      setStats({
        projects: projRes.data.pagination?.total || 0,
        investors: invRes.data.pagination?.total || 0,
        matches: matchRes.data.pagination?.total || 0,
        favorites: 0,
      });
    } catch (error) {
      console.error('Failed to load stats:', error);
    }
  };

  return (
    <MainLayout>
      <h1 style={{ marginBottom: 24 }}>欢迎回来</h1>
      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="项目总数"
              value={stats.projects}
              prefix={<ProjectOutlined style={{ color: '#2563EB' }} />}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="投资人总数"
              value={stats.investors}
              prefix={<TeamOutlined style={{ color: '#10B981' }} />}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="匹配记录"
              value={stats.matches}
              prefix={<ThunderboltOutlined style={{ color: '#F59E0B' }} />}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="收藏项目"
              value={stats.favorites}
              prefix={<StarOutlined style={{ color: '#EF4444' }} />}
            />
          </Card>
        </Col>
      </Row>
    </MainLayout>
  );
}
