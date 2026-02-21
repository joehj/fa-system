import { useState, useEffect } from 'react';
import { useRouter } from 'next/router';
import { Table, Button, Space, Tag, Modal, Form, Input, Select, InputNumber, message } from 'antd';
import { PlusOutlined, EditOutlined, DeleteOutlined, EyeOutlined, StarOutlined, StarFilled } from '@ant-design/icons';
import MainLayout from '@/components/Layout';
import { projectAPI } from '@/api';

const { Option } = Select;

const STATUS_OPTIONS = [
  { value: 'potential', label: '潜在', color: 'blue' },
  { value: 'in_progress', label: '跟进中', color: 'green' },
  { value: 'paused', label: '已暂停', color: 'orange' },
  { value: 'completed', label: '已完成', color: 'default' },
];

const INDUSTRY_OPTIONS = [
  { value: 1, label: '科技' },
  { value: 2, label: '医疗健康' },
  { value: 3, label: '消费' },
  { value: 4, label: '金融' },
  { value: 5, label: '制造业' },
];

const STAGE_OPTIONS = [
  { value: 1, label: '天使轮' },
  { value: 2, label: 'PreA' },
  { value: 3, label: 'A轮' },
  { value: 4, label: 'B轮' },
  { value: 5, label: 'C轮' },
  { value: 6, label: 'D轮及以上' },
  { value: 7, label: 'PreIPO' },
];

export default function ProjectsPage() {
  const router = useRouter();
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(false);
  const [pagination, setPagination] = useState({ page: 1, page_size: 20, total: 0 });
  const [modalVisible, setModalVisible] = useState(false);
  const [editingProject, setEditingProject] = useState<any>(null);
  const [form] = Form.useForm();

  useEffect(() => {
    loadProjects();
  }, [pagination.page, pagination.page_size]);

  const loadProjects = async () => {
    setLoading(true);
    try {
      const response = await projectAPI.getList({
        page: pagination.page,
        page_size: pagination.page_size,
      });
      if (response.data.code === 200) {
        setProjects(response.data.data);
        setPagination({ ...pagination, total: response.data.pagination.total });
      }
    } catch (error) {
      message.error('加载项目失败');
    } finally {
      setLoading(false);
    }
  };

  const handleCreate = () => {
    setEditingProject(null);
    form.resetFields();
    setModalVisible(true);
  };

  const handleEdit = async (record: any) => {
    setEditingProject(record);
    const detailRes = await projectAPI.getById(record.id);
    if (detailRes.data.code === 200) {
      form.setFieldsValue(detailRes.data.data);
      setModalVisible(true);
    }
  };

  const handleDelete = async (id: number) => {
    Modal.confirm({
      title: '确认删除',
      content: '确定要删除这个项目吗？',
      onOk: async () => {
        try {
          await projectAPI.delete(id);
          message.success('删除成功');
          loadProjects();
        } catch (error) {
          message.error('删除失败');
        }
      },
    });
  };

  const handleFavorite = async (record: any) => {
    try {
      if (record.is_favorited) {
        await projectAPI.unfavorite(record.id);
      } else {
        await projectAPI.favorite(record.id);
      }
      loadProjects();
    } catch (error) {
      message.error('操作失败');
    }
  };

  const handleSubmit = async () => {
    try {
      const values = await form.validateFields();
      if (editingProject) {
        await projectAPI.update(editingProject.id, values);
        message.success('更新成功');
      } else {
        await projectAPI.create(values);
        message.success('创建成功');
      }
      setModalVisible(false);
      loadProjects();
    } catch (error) {
      message.error('操作失败');
    }
  };

  const columns = [
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => {
        const option = STATUS_OPTIONS.find(s => s.value === status);
        return <Tag color={option?.color}>{option?.label}</Tag>;
      },
    },
    {
      title: '项目简称',
      dataIndex: 'short_name',
      key: 'short_name',
    },
    {
      title: '公司名称',
      dataIndex: 'company_name',
      key: 'company_name',
    },
    {
      title: '融资金额',
      key: 'amount',
      render: (_: any, record: any) => {
        if (record.amount_min && record.amount_max) {
          return `${record.amount_min}-${record.amount_max}万`;
        }
        return '-';
      },
    },
    {
      title: '创建时间',
      dataIndex: 'created_at',
      key: 'created_at',
      render: (date: string) => date?.split('T')[0],
    },
    {
      title: '操作',
      key: 'action',
      render: (_: any, record: any) => (
        <Space>
          <Button type="link" icon={record.is_favorited ? <StarFilled style={{ color: '#F59E0B' }} /> : <StarOutlined />} onClick={() => handleFavorite(record)} />
          <Button type="link" icon={<EyeOutlined />} onClick={() => router.push(`/projects/${record.id}`)} />
          <Button type="link" icon={<EditOutlined />} onClick={() => handleEdit(record)} />
          <Button type="link" danger icon={<DeleteOutlined />} onClick={() => handleDelete(record.id)} />
        </Space>
      ),
    },
  ];

  return (
    <MainLayout>
      <div style={{ marginBottom: 16 }}>
        <Button type="primary" icon={<PlusOutlined />} onClick={handleCreate}>
          新建项目
        </Button>
      </div>
      <Table
        columns={columns}
        dataSource={projects}
        rowKey="id"
        loading={loading}
        pagination={{
          current: pagination.page,
          pageSize: pagination.page_size,
          total: pagination.total,
          onChange: (page, pageSize) => setPagination({ ...pagination, page, page_size: pageSize }),
        }}
      />

      <Modal
        title={editingProject ? '编辑项目' : '新建项目'}
        open={modalVisible}
        onOk={handleSubmit}
        onCancel={() => setModalVisible(false)}
        width={600}
      >
        <Form form={form} layout="vertical">
          <Form.Item name="short_name" label="项目简称" rules={[{ required: true, message: '请输入项目简称' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="company_name" label="公司全称" rules={[{ required: true, message: '请输入公司全称' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="industry_id" label="行业">
            <Select>
              {INDUSTRY_OPTIONS.map(opt => <Option key={opt.value} value={opt.value}>{opt.label}</Option>)}
            </Select>
          </Form.Item>
          <Form.Item name="stage_id" label="融资阶段">
            <Select>
              {STAGE_OPTIONS.map(opt => <Option key={opt.value} value={opt.value}>{opt.label}</Option>)}
            </Select>
          </Form.Item>
          <Form.Item name="amount_min" label="融资金额下限（万元）">
            <InputNumber style={{ width: '100%' }} />
          </Form.Item>
          <Form.Item name="amount_max" label="融资金额上限（万元）">
            <InputNumber style={{ width: '100%' }} />
          </Form.Item>
          <Form.Item name="valuation" label="项目估值（万元）">
            <InputNumber style={{ width: '100%' }} />
          </Form.Item>
          <Form.Item name="status" label="项目状态">
            <Select>
              {STATUS_OPTIONS.map(opt => <Option key={opt.value} value={opt.value}>{opt.label}</Option>)}
            </Select>
          </Form.Item>
          <Form.Item name="remark" label="备注">
            <Input.TextArea rows={3} />
          </Form.Item>
        </Form>
      </Modal>
    </MainLayout>
  );
}
