import { useState, useEffect } from 'react';
import { useRouter } from 'next/router';
import { Table, Button, Space, Tag, Modal, Form, Input, Select, InputNumber, message } from 'antd';
import { PlusOutlined, EditOutlined, DeleteOutlined, EyeOutlined, StarOutlined, StarFilled } from '@ant-design/icons';
import MainLayout from '@/components/Layout';
import { investorAPI } from '@/api';

const { Option } = Select;
const { TextArea } = Input;

const TYPE_OPTIONS = [
  { value: 'vc', label: 'VC' },
  { value: 'pe', label: 'PE' },
  { value: 'angel', label: '天使' },
  { value: 'corporate', label: '产业资本' },
  { value: 'other', label: '其他' },
];

export default function InvestorsPage() {
  const router = useRouter();
  const [investors, setInvestors] = useState([]);
  const [loading, setLoading] = useState(false);
  const [pagination, setPagination] = useState({ page: 1, page_size: 20, total: 0 });
  const [modalVisible, setModalVisible] = useState(false);
  const [editingInvestor, setEditingInvestor] = useState<any>(null);
  const [form] = Form.useForm();

  useEffect(() => {
    loadInvestors();
  }, [pagination.page, pagination.page_size]);

  const loadInvestors = async () => {
    setLoading(true);
    try {
      const response = await investorAPI.getList({
        page: pagination.page,
        page_size: pagination.page_size,
      });
      if (response.data.code === 200) {
        setInvestors(response.data.data);
        setPagination({ ...pagination, total: response.data.pagination.total });
      }
    } catch (error) {
      message.error('加载投资人失败');
    } finally {
      setLoading(false);
    }
  };

  const handleCreate = () => {
    setEditingInvestor(null);
    form.resetFields();
    setModalVisible(true);
  };

  const handleEdit = async (record: any) => {
    setEditingInvestor(record);
    const detailRes = await investorAPI.getById(record.id);
    if (detailRes.data.code === 200) {
      form.setFieldsValue(detailRes.data.data);
      setModalVisible(true);
    }
  };

  const handleDelete = async (id: number) => {
    Modal.confirm({
      title: '确认删除',
      content: '确定要删除这个投资人吗？',
      onOk: async () => {
        try {
          await investorAPI.delete(id);
          message.success('删除成功');
          loadInvestors();
        } catch (error) {
          message.error('删除失败');
        }
      },
    });
  };

  const handleFavorite = async (record: any) => {
    try {
      await investorAPI.favorite(record.id);
      loadInvestors();
    } catch (error) {
      message.error('操作失败');
    }
  };

  const handleSubmit = async () => {
    try {
      const values = await form.validateFields();
      const investorData = {
        name: values.name,
        short_name: values.short_name,
        type: values.type,
        founded_year: values.founded_year,
        scale: values.scale,
        address: values.address,
        description: values.description,
        preference: {
          industry_ids: values.industry_ids ? [values.industry_ids] : [],
          stage_ids: values.stage_ids ? [values.stage_ids] : [],
          amount_min: values.amount_min,
          amount_max: values.amount_max,
        },
      };
      
      if (editingInvestor) {
        await investorAPI.update(editingInvestor.id, investorData);
        message.success('更新成功');
      } else {
        await investorAPI.create(investorData);
        message.success('创建成功');
      }
      setModalVisible(false);
      loadInvestors();
    } catch (error) {
      message.error('操作失败');
    }
  };

  const columns = [
    {
      title: '机构名称',
      dataIndex: 'name',
      key: 'name',
    },
    {
      title: '类型',
      dataIndex: 'type',
      key: 'type',
      render: (type: string) => {
        const option = TYPE_OPTIONS.find(t => t.value === type);
        return option?.label || '-';
      },
    },
    {
      title: '偏好行业',
      key: 'preference',
      render: (_: any, record: any) => {
        return record.preference?.industries?.join(', ') || '-';
      },
    },
    {
      title: '投资金额',
      key: 'amount',
      render: (_: any, record: any) => {
        const pref = record.preference;
        if (pref?.amount_range && pref.amount_range !== '不限') {
          return pref.amount_range + '万';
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
          <Button type="link" icon={<EyeOutlined />} onClick={() => router.push(`/investors/${record.id}`)} />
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
          新建投资人
        </Button>
      </div>
      <Table
        columns={columns}
        dataSource={investors}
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
        title={editingInvestor ? '编辑投资人' : '新建投资人'}
        open={modalVisible}
        onOk={handleSubmit}
        onCancel={() => setModalVisible(false)}
        width={600}
      >
        <Form form={form} layout="vertical">
          <Form.Item name="name" label="机构名称" rules={[{ required: true, message: '请输入机构名称' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="short_name" label="机构简称">
            <Input />
          </Form.Item>
          <Form.Item name="type" label="机构类型">
            <Select>
              {TYPE_OPTIONS.map(opt => <Option key={opt.value} value={opt.value}>{opt.label}</Option>)}
            </Select>
          </Form.Item>
          <Form.Item name="founded_year" label="成立年份">
            <InputNumber style={{ width: '100%' }} />
          </Form.Item>
          <Form.Item name="scale" label="管理规模">
            <Input placeholder="如：100亿+" />
          </Form.Item>
          <Form.Item name="address" label="地址">
            <Input />
          </Form.Item>
          <Form.Item name="description" label="机构简介">
            <TextArea rows={3} />
          </Form.Item>
          <Form.Item name="industry_ids" label="偏好行业">
            <Select>
              <Option value={1}>科技</Option>
              <Option value={2}>医疗健康</Option>
              <Option value={3}>消费</Option>
              <Option value={4}>金融</Option>
              <Option value={5}>制造业</Option>
            </Select>
          </Form.Item>
          <Form.Item name="stage_ids" label="偏好阶段">
            <Select>
              <Option value={1}>天使轮</Option>
              <Option value={2}>PreA</Option>
              <Option value={3}>A轮</Option>
              <Option value={4}>B轮</Option>
              <Option value={5}>C轮</Option>
            </Select>
          </Form.Item>
          <Form.Item name="amount_min" label="投资金额下限（万元）">
            <InputNumber style={{ width: '100%' }} />
          </Form.Item>
          <Form.Item name="amount_max" label="投资金额上限（万元）">
            <InputNumber style={{ width: '100%' }} />
          </Form.Item>
        </Form>
      </Modal>
    </MainLayout>
  );
}
