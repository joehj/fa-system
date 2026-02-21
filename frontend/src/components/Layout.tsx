import { useState, useEffect } from 'react';
import { useRouter } from 'next/router';
import Link from 'next/link';
import { Layout, Menu, Avatar, Dropdown, Card, Row, Col, Statistic } from 'antd';
import {
  HomeOutlined,
  ProjectOutlined,
  TeamOutlined,
  ThunderboltOutlined,
  UserOutlined,
  LogoutOutlined,
} from '@ant-design/icons';
import { useAuthStore } from '@/store/auth';
import { authAPI } from '@/api';

const { Header, Content, Sider } = Layout;

export default function MainLayout({ children }: { children: React.ReactNode }) {
  const router = useRouter();
  const { user, logout, isAuthenticated } = useAuthStore();
  const [collapsed, setCollapsed] = useState(false);

  useEffect(() => {
    if (!isAuthenticated) {
      router.push('/login');
    }
  }, [isAuthenticated, router]);

  const handleLogout = () => {
    logout();
    router.push('/login');
  };

  const userMenu = {
    items: [
      { key: 'profile', label: '个人设置', icon: <UserOutlined /> },
      { type: 'divider' as const },
      { key: 'logout', label: '退出登录', icon: <LogoutOutlined />, onClick: handleLogout },
    ],
  };

  const menuItems = [
    { key: '/', icon: <HomeOutlined />, label: <Link href="/">首页</Link> },
    { key: '/projects', icon: <ProjectOutlined />, label: <Link href="/projects">项目库</Link> },
    { key: '/investors', icon: <TeamOutlined />, label: <Link href="/investors">投资人</Link> },
    { key: '/matches', icon: <ThunderboltOutlined />, label: <Link href="/matches">智能匹配</Link> },
  ];

  if (!isAuthenticated) return null;

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider
        collapsible
        collapsed={collapsed}
        onCollapse={setCollapsed}
        theme="light"
        style={{ borderRight: '1px solid #f0f0f0' }}
      >
        <div style={{ height: 64, display: 'flex', alignItems: 'center', justifyContent: 'center', borderBottom: '1px solid #f0f0f0' }}>
          <h2 style={{ margin: 0, color: '#2563EB', fontSize: collapsed ? 16 : 20 }}>
            {collapsed ? 'FA' : 'FA业务系统'}
          </h2>
        </div>
        <Menu
          mode="inline"
          selectedKeys={[router.pathname]}
          items={menuItems}
          style={{ borderRight: 0 }}
        />
      </Sider>
      <Layout>
        <Header style={{ background: '#fff', padding: '0 24px', display: 'flex', justifyContent: 'flex-end', alignItems: 'center', borderBottom: '1px solid #f0f0f0' }}>
          <Dropdown menu={userMenu} placement="bottomRight">
            <div style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: 8 }}>
              <Avatar icon={<UserOutlined />} src={user?.avatar} />
              <span>{user?.username}</span>
            </div>
          </Dropdown>
        </Header>
        <Content style={{ margin: 24, padding: 24, background: '#fff', borderRadius: 8, minHeight: 280 }}>
          {children}
        </Content>
      </Layout>
    </Layout>
  );
}
