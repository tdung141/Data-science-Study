from slugify import slugify
from app import create_app
from app.extensions import db
from app.models.user import User
from app.models.shop import Shop
from app.models.category import Category
from app.models.product import Product
from app.models.admin_tools import ProductView
from app.models.shop_chat import ShopConversation, ShopMessage
from app.services.inventory_service import InventoryService

app = create_app()

with app.app_context():
    if User.query.filter_by(email='admin@begau.vn').first():
        print('Seed đã tồn tại.')
    else:
        admin = User(full_name='Admin Bé Gấu', email='admin@begau.vn', role='ADMIN', status='ACTIVE')
        admin.set_password('123456')
        shop_owner = User(full_name='Minh Anh', email='shop@begau.vn', role='SHOP', status='ACTIVE')
        shop_owner.set_password('123456')
        customer = User(full_name='Khách Demo', email='user@begau.vn', role='USER', status='ACTIVE')
        customer.set_password('123456')
        db.session.add_all([admin, shop_owner, customer])
        db.session.flush()

        shop = Shop(owner_id=shop_owner.id, shop_name='Gấu Mật Ong', slug='gau-mat-ong', description='Shop gấu bông và set quà phong cách ấm áp.', banner_url='/static/uploads/teddy-flower.jpg', status='APPROVED')
        pending_shop = Shop(owner_id=customer.id, shop_name='Gian hàng chờ duyệt', slug='gian-hang-cho-duyet', description='Demo shop pending', status='PENDING')
        db.session.add_all([shop, pending_shop])
        db.session.flush()

        c1 = Category(name='Gấu bông', slug='gau-bong')
        c2 = Category(name='Set quà', slug='set-qua')
        db.session.add_all([c1, c2])
        db.session.flush()

        products = [
            Product(shop_id=shop.id, category_id=c1.id, name='Gấu Bông Capybara Khăn Len', slug=slugify('Gấu Bông Capybara Khăn Len'), short_description='Dáng tròn dễ ôm, hợp tặng sinh nhật.', description='Mẫu capybara nâu ấm với khăn len mềm.', price=390000, stock=4, status='PUBLISHED', cover_image='/static/uploads/capybara.jpg', material='Bông mịn', color='Nâu', size_info='35cm', tags='gấu,quà,sinh nhật,capybara', occasion='sinh nhật', gift_style='ấm áp', ai_keywords='sinh nhật,bạn gái,bạn thân,ấm áp,dễ thương', selling_points='Mẫu ôm rất êm và lên ảnh quà tặng cực đẹp. Hợp làm món quà an toàn cho nhiều đối tượng.', low_stock_threshold=5),
            Product(shop_id=shop.id, category_id=c1.id, name='Gấu Dâu Hồng', slug=slugify('Gấu Dâu Hồng'), short_description='Mẫu hồng ngọt ngào cho quà dễ thương.', description='Phù hợp tặng người yêu hoặc bé gái.', price=299000, stock=3, status='PUBLISHED', cover_image='/static/uploads/strawberry-bear.jpg', material='Bông cao cấp', color='Hồng', size_info='40cm', tags='gấu,quà,sinh nhật,bé gái', occasion='sinh nhật', gift_style='dễ thương', ai_keywords='bạn gái,người yêu,sinh nhật,màu hồng,dễ thương', selling_points='Tone hồng ngọt ngào nên rất dễ làm người nhận thích ngay khi mở quà. Giá dưới 300k nên chốt đơn khá nhẹ.', low_stock_threshold=4),
            Product(shop_id=shop.id, category_id=c1.id, name='Gấu Trúc Ống Tre', slug=slugify('Gấu Trúc Ống Tre'), short_description='Tone xanh nhẹ, hợp quà cho bé.', description='Mẫu panda đáng yêu cùng ống tre.', price=450000, stock=10, status='PUBLISHED', cover_image='/static/uploads/panda.jpg', material='Bông mềm', color='Trắng xanh', size_info='30cm', tags='gấu,bé,quà', occasion='bé', target_age='trẻ em', gift_style='nhỏ gọn', ai_keywords='bé gái,bé trai,quà cho bé,mềm mại', selling_points='Dáng gọn và thân thiện nên rất hợp làm quà cho bé.', low_stock_threshold=5),
            Product(shop_id=shop.id, category_id=c2.id, name='Set Quà Gấu Teddy Hoa Vàng', slug=slugify('Set Quà Gấu Teddy Hoa Vàng'), short_description='Combo quà sang và gọn gàng.', description='Có gấu nhỏ và bó hoa vàng.', price=520000, stock=2, status='PUBLISHED', cover_image='/static/uploads/teddy-flower.jpg', material='Vải mềm', color='Vàng kem', size_info='Combo', tags='set,quà,sinh nhật,combo', occasion='kỷ niệm', gift_style='sang trọng', ai_keywords='kỷ niệm,bạn gái,người yêu,set quà,sang trọng', selling_points='Nhìn đầy đặn như một set quà hoàn chỉnh nên rất dễ chốt đơn khi khách muốn tặng ngay.', low_stock_threshold=3),
            Product(shop_id=shop.id, category_id=c2.id, name='Hộp Quà Snack Và Gấu Mini', slug=slugify('Hộp Quà Snack Và Gấu Mini'), short_description='Set quà giá mềm, dễ chốt đơn.', description='Phù hợp quà nhỏ, ngân sách vừa.', price=220000, stock=15, status='PUBLISHED', cover_image='/static/uploads/gift-set.jpg', material='Combo', color='Hồng kem', size_info='Hộp', tags='set,quà,giá mềm,combo', occasion='quà tặng', gift_style='dễ thương', ai_keywords='dưới 300k,quà nhỏ,set quà,ngân sách thấp', selling_points='Ngân sách nhẹ nhưng vẫn đủ cảm giác chỉnh chu khi tặng.', low_stock_threshold=5),
        ]
        db.session.add_all(products)
        db.session.flush()

        for product in products:
            for _ in range(max(2, 8 - product.stock)):
                db.session.add(ProductView(product_id=product.id, user_id=customer.id, source='SEED'))

        conversation = ShopConversation(shop_id=shop.id, admin_id=admin.id, subject='Hỗ trợ vận hành shop')
        db.session.add(conversation)
        db.session.flush()
        db.session.add_all([
            ShopMessage(conversation_id=conversation.id, sender_id=admin.id, sender_role='ADMIN', message='Chào shop, đây là kênh chat riêng để trao đổi tồn kho, duyệt sản phẩm và hỗ trợ vận hành.'),
            ShopMessage(conversation_id=conversation.id, sender_id=shop_owner.id, sender_role='SHOP', message='Dạ em đã nhận được. Khi nào thiếu hàng em sẽ nhắn admin hỗ trợ thêm ạ.'),
        ])

        db.session.commit()
        InventoryService.refresh_admin_alerts()
        print('Đã seed dữ liệu demo.')
