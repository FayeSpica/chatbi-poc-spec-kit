#!/usr/bin/env python3
"""
创建示例数据库

在Docker MySQL中创建示例数据库和测试数据
"""
import pymysql
import random
from datetime import datetime, timedelta

# 连接配置
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'rootpassword',
    'charset': 'utf8mb4'
}

def create_sample_database():
    """创建示例数据库和测试数据"""
    
    print("=" * 60)
    print("ChatBI - 创建示例数据库")
    print("=" * 60)
    print()
    
    try:
        # 连接到MySQL
        print("📡 连接到MySQL...")
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print("✓ 连接成功")
        
        # 创建示例数据库
        print()
        print("📋 创建示例数据库 'chatbi_demo'...")
        cursor.execute("DROP DATABASE IF EXISTS chatbi_demo")
        cursor.execute("CREATE DATABASE chatbi_demo CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        cursor.execute("USE chatbi_demo")
        print("✓ 数据库创建成功")
        
        # 创建销售记录表
        print()
        print("📋 创建表：销售记录...")
        cursor.execute("""
            CREATE TABLE 销售记录 (
                id INT AUTO_INCREMENT PRIMARY KEY,
                订单号 VARCHAR(50) UNIQUE NOT NULL,
                产品名称 VARCHAR(100) NOT NULL,
                产品类别 VARCHAR(50) NOT NULL,
                销售数量 INT NOT NULL,
                单价 DECIMAL(10, 2) NOT NULL,
                销售额 DECIMAL(12, 2) NOT NULL,
                销售日期 DATE NOT NULL,
                销售区域 VARCHAR(50) NOT NULL,
                销售员 VARCHAR(50) NOT NULL,
                客户名称 VARCHAR(100),
                备注 TEXT,
                创建时间 DATETIME DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_date (销售日期),
                INDEX idx_product (产品名称),
                INDEX idx_region (销售区域)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)
        print("✓ 销售记录表创建成功")
        
        # 准备测试数据
        products = [
            ('笔记本电脑', '电子产品', 5999.00),
            ('台式电脑', '电子产品', 4599.00),
            ('显示器', '电子产品', 1299.00),
            ('键盘', '外设', 299.00),
            ('鼠标', '外设', 199.00),
            ('耳机', '外设', 599.00),
            ('办公椅', '办公家具', 899.00),
            ('办公桌', '办公家具', 1499.00),
            ('打印机', '办公设备', 1999.00),
            ('扫描仪', '办公设备', 899.00),
        ]
        
        regions = ['北京', '上海', '广州', '深圳', '杭州', '成都']
        salespeople = ['张三', '李四', '王五', '赵六', '钱七', '孙八']
        customers = ['A公司', 'B公司', 'C公司', 'D公司', 'E公司', 'F公司', '个人客户']
        
        # 生成测试数据
        print()
        print("📋 生成测试数据（200条记录）...")
        
        base_date = datetime.now() - timedelta(days=180)
        records = []
        
        for i in range(200):
            product_name, category, price = random.choice(products)
            quantity = random.randint(1, 10)
            amount = price * quantity
            sale_date = base_date + timedelta(days=random.randint(0, 180))
            region = random.choice(regions)
            salesperson = random.choice(salespeople)
            customer = random.choice(customers)
            
            order_no = f"ORD{sale_date.strftime('%Y%m%d')}{i:04d}"
            
            records.append((
                order_no, product_name, category, quantity, price, amount,
                sale_date.date(), region, salesperson, customer
            ))
        
        # 批量插入
        cursor.executemany("""
            INSERT INTO 销售记录 
            (订单号, 产品名称, 产品类别, 销售数量, 单价, 销售额, 销售日期, 销售区域, 销售员, 客户名称)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, records)
        
        conn.commit()
        print(f"✓ 已插入 {len(records)} 条销售记录")
        
        # 创建客户信息表
        print()
        print("📋 创建表：客户信息...")
        cursor.execute("""
            CREATE TABLE 客户信息 (
                id INT AUTO_INCREMENT PRIMARY KEY,
                客户编号 VARCHAR(50) UNIQUE NOT NULL,
                客户名称 VARCHAR(100) NOT NULL,
                联系人 VARCHAR(50),
                联系电话 VARCHAR(20),
                客户类型 VARCHAR(20) NOT NULL,
                所属区域 VARCHAR(50) NOT NULL,
                信用等级 VARCHAR(20) DEFAULT '普通',
                注册日期 DATE NOT NULL,
                累计消费 DECIMAL(12, 2) DEFAULT 0,
                创建时间 DATETIME DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_name (客户名称),
                INDEX idx_type (客户类型)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)
        print("✓ 客户信息表创建成功")
        
        # 插入客户数据
        customer_data = [
            (f'CUST{i:04d}', name, f'联系人{i}', f'138{i:08d}', 
             random.choice(['企业客户', '个人客户']), 
             random.choice(regions),
             random.choice(['普通', '银卡', '金卡', 'VIP']),
             (datetime.now() - timedelta(days=random.randint(30, 365))).date(),
             random.randint(10000, 500000))
            for i, name in enumerate(customers, 1)
        ]
        
        cursor.executemany("""
            INSERT INTO 客户信息 
            (客户编号, 客户名称, 联系人, 联系电话, 客户类型, 所属区域, 信用等级, 注册日期, 累计消费)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, customer_data)
        
        conn.commit()
        print(f"✓ 已插入 {len(customer_data)} 条客户记录")
        
        # 显示统计信息
        print()
        print("=" * 60)
        print("✅ 示例数据库创建成功！")
        print("=" * 60)
        print()
        print("📊 数据统计:")
        
        cursor.execute("SELECT COUNT(*) FROM 销售记录")
        sales_count = cursor.fetchone()[0]
        print(f"  销售记录: {sales_count} 条")
        
        cursor.execute("SELECT SUM(销售额) FROM 销售记录")
        total_sales = cursor.fetchone()[0]
        print(f"  总销售额: ¥{total_sales:,.2f}")
        
        cursor.execute("SELECT COUNT(*) FROM 客户信息")
        customer_count = cursor.fetchone()[0]
        print(f"  客户信息: {customer_count} 条")
        
        cursor.execute("SELECT COUNT(DISTINCT 产品类别) FROM 销售记录")
        category_count = cursor.fetchone()[0]
        print(f"  产品类别: {category_count} 种")
        
        cursor.execute("SELECT COUNT(DISTINCT 销售区域) FROM 销售记录")
        region_count = cursor.fetchone()[0]
        print(f"  销售区域: {region_count} 个")
        
        print()
        print("🔗 数据库连接信息:")
        print("  数据库名: chatbi_demo")
        print("  主机: localhost")
        print("  端口: 3306")
        print("  用户: chatbi")
        print("  密码: chatbipassword")
        print()
        print("💡 示例查询:")
        print("  - 今年的总销售额是多少？")
        print("  - 各个产品类别的销售情况")
        print("  - 北京地区的销售排名")
        print("  - 显示销售额最高的前10个订单")
        print("  - 各区域的客户数量")
        print()
        print("=" * 60)
        
        cursor.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = create_sample_database()
    exit(0 if success else 1)

