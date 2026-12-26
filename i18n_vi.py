# -*- coding: utf-8 -*-

__license__ = 'GPL v3'

# English msgid -> Vietnamese UI string.
# Omitted msgids stay in English: Chinese sample glyphs, title-suffix markers,
# and names that are already the same in every language.

MESSAGES = {
    'Chinese Conversion': 'Chuyển giản–phồn',
    'Plugin catalog name': 'Chinese Conversion · Chuyển giản–phồn',
    'Plugin catalog description': (
        'Chuyển sách điện tử giản thể và phồn thể ngoại tuyến bằng OpenCC, kèm công cụ văn bản ngắn trực tuyến ZhConvert (tùy chọn). Bản cộng đồng bảo trì.'),
    'Plugin catalog author': 'Sheldon (nhánh cộng đồng của Hopkins1)',
    'Plugin catalog released': 'Phát hành: 25 tháng 12, 2026',
    'Plugin catalog calibre requirement': 'Cần calibre 6.0.0 trở lên',
    'Plugin catalog platforms': 'Nền tảng: linux, osx, windows',
    'Brand dialog tagline': 'Chuyển sách điện tử ngoại tuyến, kèm công cụ văn bản ngắn trực tuyến tùy chọn',
    'Chinese Punctuation': 'Dấu câu tiếng Trung',
    'Interface Language:': 'Ngôn ngữ giao diện:',
    'Simplified Chinese': 'Tiếng Trung giản thể',
    'Traditional Chinese': 'Tiếng Trung phồn thể',
    'Taiwan Chinese': 'Kiểu Đài Loan',
    'Hong Kong Chinese': 'Kiểu Hồng Kông',
    'Mainland China Chinese': 'Kiểu Trung Quốc đại lục',
    'Wiki Traditional Chinese': 'Phồn thể Wiki',
    'Wiki Simplified Chinese': 'Giản thể Wiki',
    'ZhConvert mode Traditional': 'Tiếng Trung phồn thể (chung)',
    'ZhConvert mode Simplified': 'Tiếng Trung giản thể (chung)',
    'ZhConvert mode Taiwan': 'Tiếng Trung phồn thể (Đài Loan)',
    'ZhConvert mode Hong Kong': 'Tiếng Trung phồn thể (Hồng Kông)',
    'ZhConvert mode Mainland': 'Tiếng Trung giản thể (Trung Quốc đại lục)',
    'ZhConvert mode Wiki Traditional': 'Tiếng Trung phồn thể (Wiki)',
    'ZhConvert mode Wiki Simplified': 'Tiếng Trung giản thể (Wiki)',
    'ZhConvert online short-text conversion': 'Chuyển văn bản ngắn trực tuyến ZhConvert',
    'Convert selected books': 'Chuyển các sách đã chọn',
    'Minimal conversion': 'Chuyển với cấu hình tối giản',
    'Minimal config': 'Cấu hình tối giản',
    'Max config': 'Cấu hình đầy đủ',
    'Minimal conversion hint': 'Chỉ chọn giản thể hoặc phồn thể, và hướng chữ. Các tùy chọn khác giữ như cấu hình đầy đủ.',
    'To Simplified': 'Sang giản thể',
    'To Traditional': 'Sang phồn thể',
    'No changes': 'Không đổi',
    'OpenCC dictionaries': 'Từ điển tùy chỉnh',
    'Plugin version: {}': 'Phiên bản plugin: {}',
    'OpenCC dictionary version: {}': 'Từ điển OpenCC: {}',
    'Rules updated {}': 'Quy tắc cập nhật {}',
    'OpenCC dictionary version with local: {0} + {1} files ({2})': (
        'Từ điển OpenCC: {0} + bản máy (các tệp {1}: {2})'),
    'OpenCC dictionary version with custom': (
        'Từ điển OpenCC: {}. Đang dùng các chỉnh sửa tùy chỉnh của bạn'),
    'Local OpenCC dictionaries: {}': 'Từ điển OpenCC trên máy: {}',
    'OpenCC dictionaries intro': (
        'Đây là danh sách từ OpenCC đi kèm. Nguồn là OpenCC, do BYVoid bảo trì: https://github.com/BYVoid/OpenCC. Nếu sửa và lưu, lần chuyển sẽ dùng bản trên máy của bạn. Dòng bắt đầu bằng # chỉ là ghi chú và không được dùng khi chuyển.'),
    'Plugin phrase list intro': (
        'Đây là cụm từ bổ sung của plugin này. Do người phát triển bảo trì, và chỉ dùng trong plugin này. Danh sách bổ sung các từ giản thể sang phồn thể mà OpenCC chưa có, và giữ quan hệ loại trừ lẫn nhau với OpenCC. Khi bản OpenCC sau đã cho cùng kết quả, dòng đó được bỏ, nên danh sách này ngắn lại khi OpenCC đầy đủ hơn. Nếu sửa và lưu, lần chuyển sẽ dùng bản trên máy của bạn. Dòng bắt đầu bằng # chỉ là ghi chú và không được dùng khi chuyển.'),
    'Plugin simplified phrase list intro': (
        'Đây là cụm từ giản thể bổ sung của plugin này. Do người phát triển bảo trì, và chỉ dùng trong plugin này. Danh sách bổ sung các từ phồn thể sang giản thể mà OpenCC chưa có, và giữ quan hệ loại trừ lẫn nhau với OpenCC. Khi bản OpenCC sau đã cho cùng kết quả, dòng đó được bỏ, nên danh sách này ngắn lại khi OpenCC đầy đủ hơn. Nếu sửa và lưu, lần chuyển sẽ dùng bản trên máy của bạn. Dòng bắt đầu bằng # chỉ là ghi chú và không được dùng khi chuyển.'),
    'Kept characters intro': (
        'Đây là danh sách chữ giữ nguyên. Do người phát triển bảo trì, và chỉ dùng trong plugin này. Đây không phải từ điển OpenCC gốc. Chữ ở đây giữ nguyên, trừ khi một từ đã liệt kê chuyển nó. Nếu sửa và lưu, lần chuyển sẽ dùng bản trên máy của bạn.'),
    'Kept-character exceptions intro': (
        'Đây là danh sách từ vẫn chuyển các chữ đó. Do người phát triển bảo trì, và chỉ dùng trong plugin này. Đây không phải từ điển OpenCC gốc. Các từ ở đây vẫn được chuyển, ví dụ 模范 đổi thành 模範, 干部 đổi thành 幹部, 日光岩 đổi thành 日光巖. Nếu sửa và lưu, lần chuyển sẽ dùng bản trên máy của bạn.'),
    'Dictionary tip': 'Gợi ý',
    'Dictionary tip hint': 'Hiện ghi chú của từ điển đang chọn.',
    'Dictionary comment lines hint': (
        'Dòng màu xám bắt đầu bằng # chỉ là ghi chú. Chúng không được dùng khi chuyển. Xóa # ở đầu dòng để dòng đó có hiệu lực.'),
    'UserPhrases.txt template': (
        '# UserPhrases.txt — tệp từ điển tùy chỉnh (ưu tiên cao nhất)\n'
        '#\n'
        '# Mỗi dòng một cặp.\n'
        '# Giữa hai từ hãy bấm phím Tab, không bấm dấu cách.\n'
        '# Dấu cách giữa từ gốc và từ đích không có tác dụng.\n'
        '# Nhiều từ đích: từ_gốc<TAB>đíchA đíchB\n'
        '#\n'
        '# Ví dụ (khoảng trống là Tab, không phải dấu cách):\n'
        '# 服务器\t伺服器\n'
        '#\n'
        '# Bỏ # ở đầu dòng thì dòng đó mới có hiệu lực.\n'
        '# Xóa dữ liệu tùy chỉnh sẽ làm trống tệp này.\n'),
    '{} (bundled)': '{} (đi kèm)',
    '{} (local)': '{} (trên máy)',
    '{} (custom)': '{} (đã tùy chỉnh)',
    '{} (custom dictionary file)': '{} (tệp từ điển tùy chỉnh)',
    'Bundled OpenCC: {} ({})': 'Từ điển OpenCC đi kèm: {} ({})',
    'Built-in dictionaries: {}': 'Từ điển có sẵn: {}',
    'Dictionary name custom phrases': 'Cụm từ của tôi',
    'Dictionary name plugin phrases': 'Cụm từ bổ sung của plugin này',
    'Dictionary name plugin simplified phrases': 'Cụm từ giản thể bổ sung của plugin này',
    'Dictionary name kept characters': 'Chữ giữ nguyên trừ khi đã liệt kê',
    'Dictionary name kept-character exceptions': 'Từ vẫn chuyển các chữ đó',
    'Dictionary name s2t phrases': 'Cụm từ giản thể sang phồn thể',
    'Dictionary name regional phrases': 'Cách nói theo vùng',
    'Dictionary name s2t characters': 'Chữ giản thể sang phồn thể',
    'Dictionary name t2s phrases': 'Cụm từ phồn thể sang giản thể',
    'Dictionary name t2s characters': 'Chữ phồn thể sang giản thể',
    'Dictionary name t2s extra characters': 'Chữ bổ sung phồn thể sang giản thể',
    'Dictionary name Taiwan phrases': 'Cách nói Đài Loan',
    'Dictionary name Taiwan phrases reverse': 'Cách nói Đài Loan, chiều ngược',
    'Dictionary name Taiwan variants': 'Dạng chữ Đài Loan',
    'Dictionary name Taiwan variant phrases': 'Cụm từ dạng chữ Đài Loan',
    'Dictionary name Taiwan variants reverse': 'Dạng chữ Đài Loan, chiều ngược',
    'Dictionary name Taiwan variant phrases reverse': 'Cụm từ dạng chữ Đài Loan, chiều ngược',
    'Dictionary name Hong Kong phrases': 'Cách nói Hồng Kông',
    'Dictionary name Hong Kong phrases reverse': 'Cách nói Hồng Kông, chiều ngược',
    'Dictionary name Hong Kong variants': 'Dạng chữ Hồng Kông',
    'Dictionary name Hong Kong variant phrases': 'Cụm từ dạng chữ Hồng Kông',
    'Dictionary name Hong Kong variants reverse': 'Dạng chữ Hồng Kông, chiều ngược',
    'Dictionary name Hong Kong variant phrases reverse': 'Cụm từ dạng chữ Hồng Kông, chiều ngược',
    'Dictionary name Japanese characters': 'Chữ Nhật dạng mới',
    'Dictionary name Japanese phrases': 'Cụm từ chữ Nhật dạng mới',
    'Dictionary name Japanese characters reverse': 'Chữ Nhật dạng mới, chiều ngược',
    'Dictionary name compatibility characters': 'Chữ tương thích',
    'Dictionary header plugin phrases': (
        '# Cụm từ bổ sung của plugin này. Do người phát triển bảo trì, và chỉ dùng trong plugin này.\n'
        '# Danh sách này bổ sung các từ giản thể sang phồn thể mà OpenCC chưa có.\n'
        '# Danh sách giữ quan hệ loại trừ lẫn nhau với OpenCC: một từ chỉ ở đây khi OpenCC vẫn chuyển nó thành dạng khác.\n'
        '# Khi bản OpenCC sau đã cho cùng kết quả, dòng đó được bỏ, nên danh sách này ngắn lại khi OpenCC đầy đủ hơn.\n'
        '# Ví dụ: 英里 vẫn là 英里, 洋面 vẫn là 洋面, 书云 đổi thành 書云.\n'
        '# Cụm từ của tôi được ưu tiên hơn danh sách này. Giữa hai từ hãy nhấn Tab, không dùng dấu cách.\n'
        '# Dòng bắt đầu bằng # chỉ là ghi chú và không dùng để chuyển.\n'),
    'Dictionary header plugin simplified phrases': (
        '# Cụm từ giản thể bổ sung của plugin này. Do người phát triển bảo trì, và chỉ dùng trong plugin này.\n'
        '# Danh sách này bổ sung các từ phồn thể sang giản thể mà OpenCC chưa có.\n'
        '# Danh sách giữ quan hệ loại trừ lẫn nhau với OpenCC: một từ chỉ ở đây khi OpenCC vẫn chuyển nó thành dạng khác.\n'
        '# Khi bản OpenCC sau đã cho cùng kết quả, dòng đó được bỏ, nên danh sách này ngắn lại khi OpenCC đầy đủ hơn.\n'
        '# Chữ còn thiếu: 牠 đổi thành 它, 囓 đổi thành 啮, 暱 đổi thành 昵, 瞇 đổi thành 眯.\n'
        '# Từ Đài Loan còn thiếu: 遊標 đổi thành 光标, 行銷 đổi thành 营销.\n'
        '# Trợ từ và tách từ: 瞭 đổi thành 了, 彷彿 đổi thành 仿佛, 復甦 đổi thành 复苏, 憑藉 đổi thành 凭借.\n'
        '# Cụm từ của tôi được ưu tiên hơn danh sách này. Giữa hai từ hãy nhấn Tab, không dùng dấu cách.\n'
        '# Dòng bắt đầu bằng # chỉ là ghi chú và không dùng để chuyển.\n'),
    'Dictionary header kept characters': (
        '# Chữ giữ nguyên trừ khi đã liệt kê. Do người phát triển bảo trì, và chỉ dùng trong plugin này.\n'
        '# Đây không phải từ điển OpenCC gốc. Chữ ở đây giữ nguyên, trừ khi một từ đã liệt kê chuyển nó.\n'
        '# Các chữ là 范, 岳, 征, 干 và 岩. Tên như 范仲淹, 长征, 长干行 và 岩田聪 vẫn giữ nguyên.\n'
        '# Các từ vẫn chuyển nằm ở “Từ vẫn chuyển các chữ đó”. Cụm từ của tôi được ưu tiên hơn.\n'
        '# Dòng bắt đầu bằng # chỉ là ghi chú và không dùng để chuyển.\n'),
    'Dictionary header kept-character exceptions': (
        '# Từ vẫn chuyển các chữ đó. Do người phát triển bảo trì, và chỉ dùng trong plugin này.\n'
        '# Đây không phải từ điển OpenCC gốc. Quy tắc giữ chữ để 范, 岳, 征, 干 và 岩 vẫn giữ nguyên, chỉ các từ trong danh sách này mới đổi.\n'
        '# Ví dụ: 模范 đổi thành 模範, 干部 đổi thành 幹部, 日光岩 đổi thành 日光巖.\n'
        '# Cụm từ của tôi được ưu tiên hơn danh sách này. Giữa hai từ hãy nhấn Tab, không dùng dấu cách.\n'
        '# Dòng bắt đầu bằng # chỉ là ghi chú và không dùng để chuyển.\n'),
    'Dictionary header OpenCC source': (
        '# Danh sách này lấy từ OpenCC.\n'
        '# Người bảo trì: BYVoid\n'
        '# Kho mã: https://github.com/BYVoid/OpenCC\n'
        '# Giấy phép: Apache-2.0\n'
        '# Nếu sửa và lưu, lần chuyển sẽ dùng bản trên máy của bạn.\n'
        '# Dòng bắt đầu bằng # chỉ là ghi chú và không dùng để chuyển.\n'),
    'Dictionary header OpenCC generated phrases': (
        '# Danh sách này lấy từ OpenCC. OpenCC tạo nó từ danh sách cụm từ Hồng Kông và Đài Loan.\n'
        '# Người bảo trì: BYVoid\n'
        '# Kho mã: https://github.com/BYVoid/OpenCC\n'
        '# Giấy phép: Apache-2.0\n'
        '# Nếu sửa và lưu, lần chuyển sẽ dùng bản trên máy của bạn.\n'
        '# Dòng bắt đầu bằng # chỉ là ghi chú và không dùng để chuyển.\n'),
    'Dictionary header OpenCC compatibility characters': (
        '# Danh sách này lấy từ OpenCC. Dữ liệu chữ lấy từ Unicode Consortium.\n'
        '# Dữ liệu Unicode: https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt\n'
        '# Người bảo trì OpenCC: BYVoid\n'
        '# Kho mã OpenCC: https://github.com/BYVoid/OpenCC\n'
        '# Giấy phép: Apache-2.0\n'
        '# Nếu sửa và lưu, lần chuyển sẽ dùng bản trên máy của bạn.\n'
        '# Dòng bắt đầu bằng # chỉ là ghi chú và không dùng để chuyển.\n'),
    'Save local dictionary': 'Lưu từ điển tùy chỉnh',
    'Delete custom data': 'Xóa dữ liệu tùy chỉnh',
    'Open dictionary folder': 'Mở thư mục từ điển tùy chỉnh',
    'Save changes to {}?': 'Lưu các thay đổi của “{}”?',
    'Restore the bundled OpenCC file for {}? Local edits will be discarded.': (
        'Xóa các chỉnh sửa tùy chỉnh của “{}”? Lần chuyển sẽ dùng lại từ điển có sẵn.'),
    'Delete custom phrase data? The default instructions will be restored.': (
        'Xóa dữ liệu cụm từ tùy chỉnh? Hướng dẫn mặc định của ngôn ngữ hiện tại sẽ được khôi phục.'),
    'Saved local dictionary: {}': 'Đã lưu. Lần chuyển sẽ dùng bản tùy chỉnh của “{}”.',
    'Restored bundled dictionary: {}': 'Đã xóa chỉnh sửa tùy chỉnh của “{}”. Từ điển có sẵn đang được dùng lại.',
    'Custom data cleared. Default instructions restored.': (
        'Đã xóa dữ liệu tùy chỉnh và khôi phục hướng dẫn mặc định của ngôn ngữ hiện tại.'),
    'Could not save the local dictionary.': 'Không lưu được từ điển này. Hãy thử lại.',
    'This dictionary is already using the bundled file.': 'Từ điển này không có chỉnh sửa tùy chỉnh để xóa.',
    'Phrase direction s2t': 'Giản thể → phồn thể (chung)',
    'Phrase direction s2tw': 'Giản thể → Đài Loan',
    'Phrase direction s2hk': 'Giản thể → Hồng Kông',
    'Phrase direction t2s': 'Phồn thể → giản thể',
    'Phrase direction tw2s': 'Đài Loan → giản thể',
    'Phrase direction hk2s': 'Hồng Kông → giản thể',
    'Phrase direction t2tw': 'Phồn thể → Đài Loan',
    'Phrase direction t2hk': 'Phồn thể → Hồng Kông',
    'Custom phrases intro': (
        'Danh sách này dùng để thêm cụm từ của bạn. Khi chuyển, các cụm này được dùng trước. Chọn hướng chuyển, nhập cụm gốc và cụm đích, rồi bấm Thêm.'),
    'Search custom phrases': 'Tìm cụm đã thêm',
    'Search results': 'Kết quả tìm',
    'Search all dictionaries': 'Tìm trong mọi từ điển',
    'Search all dictionaries hint': (
        'Tìm trong mọi từ điển trên máy, gồm danh sách đi kèm và cụm từ của bạn. Mọi mục khớp đều được hiện ra.'),
    'Dictionary': 'Từ điển',
    'Dictionary search hits: {}': '{} mục khớp',
    'Dictionary search no hits': 'Không có mục khớp.',
    'Dictionary search blank hint': (
        'Nhập một chữ hoặc từ để tìm trong mọi từ điển. Nhấn Esc để rời ô tìm.'),
    'Conversion direction': 'Hướng chuyển',
    'Original phrase': 'Cụm gốc',
    'Target phrase': 'Cụm đích',
    'Add phrase': 'Thêm',
    'Clear search input': 'Xóa ô tìm',
    'Swap phrase sides': 'Đổi chỗ',
    'Swap phrase sides hint': 'Đổi chỗ cụm gốc và cụm đích.',
    'Search add phrase hint': (
        'Từ vừa tìm đã được điền sẵn. Nếu hướng bị ngược, hãy đổi hai ô rồi thêm.'),
    'Update phrase': 'Cập nhật',
    'Delete phrase': 'Xóa',
    'This phrase is already added.': 'Cụm này đã được thêm.',
    'Enter both phrases.': 'Hãy nhập cả cụm gốc và cụm đích.',
    'Select a phrase to update.': 'Chọn một cụm trong danh sách để cập nhật.',
    'Select a phrase to delete.': 'Chọn một cụm trong danh sách để xóa.',
    'Clear custom phrases?': 'Xóa mọi cụm tùy chỉnh? Không hoàn tác được.',
    'No custom phrases to clear.': 'Không có cụm tùy chỉnh để xóa.',
    'Cleared custom phrases.': 'Đã xóa các cụm từ tùy chỉnh của bạn.',
    'Conversion mode:': 'Chế độ chuyển:',
    'Convert to:': 'Chuyển thành:',
    'Text to send:': 'Chữ sẽ gửi:',
    'Text to convert:': 'Chữ cần chuyển:',
    'Converted result:': 'Kết quả:',
    'Clear': 'Xóa trắng',
    'Copy result': 'Sao chép kết quả',
    'Send for conversion': 'Gửi để chuyển',
    'Convert': 'Chuyển',
    'ZhConvert input byte count': 'Kích thước UTF-8: {count} / {limit} byte',
    'ZhConvert short-text intro': 'Chuyển văn bản ngắn bằng ZhConvert:',
    'ZhConvert footer note': (
        '<a href="{url}">ZhConvert</a> là công cụ chuyển trực tuyến tốt, có API chuyển miễn phí. Cửa sổ này không phải tính năng ngoại tuyến.'),
    'ZhConvert persistent privacy notice': (
        'Công cụ trực tuyến tùy chọn: chỉ chữ nhập tại đây được gửi tới dịch vụ bên thứ ba. Chương trình này dùng <a href="{url}">API ZhConvert</a>; dùng ZhConvert cho mục đích thương mại phải trả phí. Chuyển sách điện tử vẫn hoàn toàn ngoại tuyến.'),
    'Contacting ZhConvert…': 'Đang kết nối ZhConvert…',
    'ZhConvert result metadata': 'Chế độ: {converter} · Mô-đun: {modules} · Từ điển: {revision}',
    'ZhConvert result ready': 'Đã chuyển sang {mode}.',
    'Enter text before sending.': 'Hãy nhập chữ trước khi gửi.',
    'The selected conversion mode is not supported.': 'Chế độ chuyển đã chọn không được hỗ trợ.',
    'The text is too long for this short-text tool.': 'Chữ quá dài so với công cụ văn bản ngắn này.',
    'ZhConvert is busy or rate-limiting requests. Please try again later.': (
        'ZhConvert đang bận hoặc đang giới hạn tần suất. Hãy thử lại sau.'),
    'The ZhConvert request timed out.': 'Yêu cầu tới ZhConvert đã hết thời gian chờ.',
    'Could not connect to ZhConvert. Check your network and try again.': (
        'Không kết nối được ZhConvert. Kiểm tra mạng và thử lại.'),
    'ZhConvert returned an HTTP error.': 'ZhConvert trả về lỗi HTTP.',
    'ZhConvert could not convert this text.': 'ZhConvert không chuyển được đoạn chữ này.',
    'ZhConvert returned an invalid response.': 'ZhConvert trả về phản hồi không hợp lệ.',
    'An unexpected error occurred during online conversion.': 'Đã xảy ra lỗi không mong muốn khi chuyển trực tuyến.',
    'Traditional Chinese (Taiwan)': 'Tiếng Trung phồn thể (Đài Loan)',
    'Traditional Chinese (Hong Kong)': 'Tiếng Trung phồn thể (Hồng Kông)',
    'Update quotes: “ ”,‘ ’ -> 「 」,『 』': 'Đổi dấu ngoặc: “ ”,‘ ’ → 「 」,『 』',
    'Update quotes: 「 」,『 』 -> “ ”,‘ ’': 'Đổi dấu ngoặc: 「 」,『 』 → “ ” ,‘ ’',
    'Conversion Direction': 'Đặt hướng chuyển ngôn ngữ',
    'No Conversion': 'Không chuyển',
    'Traditional to Simplified': 'Phồn thể sang giản thể',
    'Simplified to Traditional': 'Giản thể sang phồn thể',
    'Traditional to Traditional': 'Phồn thể sang phồn thể',
    'Traditional to Traditional help': (
        'Vẫn là chữ phồn thể; chỉnh dạng chữ giữa các vùng (Trung Quốc đại lục, Hồng Kông, Đài Loan), gồm cả Hồng Kông ↔ Đài Loan.'),
    'Script detect simplified': 'Đã nhận ra tiếng Trung giản thể.',
    'Script detect traditional': 'Đã nhận ra tiếng Trung phồn thể.',
    'Writing mode detect vertical': 'Đã nhận ra bố cục dọc.',
    'Writing mode detect horizontal': 'Đã nhận ra bố cục ngang.',
    'Language Styles': 'Đặt kiểu ngôn ngữ',
    'Input:': 'Đầu vào:',
    'Output:': 'Đầu ra:',
    'Mainland': 'Tiếng Trung giản thể (Trung Quốc đại lục)',
    'Hong Kong': 'Tiếng Trung phồn thể (Hồng Kông)',
    'Taiwan': 'Tiếng Trung phồn thể (Đài Loan)',
    'Japan': 'Nhật Bản',
    'Japanese Kanji': 'Hán tự Nhật',
    'Select the origin region of the input': 'Chọn vùng gốc của chữ đầu vào',
    'Select the desired region of the output': 'Chọn vùng mong muốn của chữ đầu ra',
    'Use output target phrases if possible': 'Đổi sang cách nói của vùng đích',
    'Use target region phrases help': (
        'Đổi cả từ sang cách nói của vùng đích. Sang Đài Loan, “软件” thành “軟體”, và “程序” thành “程式”.'),
    'Check to allow region specific word replacements if available': (
        'Chọn để thay từ theo thói quen vùng khi có sẵn'),
    'Use Jieba segmentation (experimental)': 'Tách từ rồi mới chuyển',
    'Use Jieba segmentation help': (
        'Tách văn bản thành từ trước khi chuyển, nên một từ như “王后” ít bị cắt đôi. Lần chạy đầu có thể chậm hơn một chút.'),
    'OpenCC segmentation mode: {0}': 'Chế độ tách từ OpenCC: {0}',
    'Segmentation: Jieba': 'Tách từ rồi mới chuyển: Jieba',
    'Segmentation: OpenCC mmseg': 'Tách từ rồi mới chuyển: OpenCC mmseg',
    'Jieba segmentation samples:': 'Mẫu tách từ:',
    'No Jieba segmentation samples recorded for this book.': 'Sách này không có mẫu tách từ nào được ghi lại.',
    '----Log Jieba samples begin----': '----Bắt đầu mẫu tách từ----',
    '----Log Jieba samples end----': '----Kết thúc mẫu tách từ----',
    'Use Jieba segmentation before OpenCC conversion (Default: False)': (
        'Tách từ trước OpenCC (mặc định: bật)'),
    'MediaWiki post-processing': 'Từ vùng của Wikipedia',
    'MediaWiki post-processing help': (
        'Thêm từ vùng mà Wikipedia dùng cho Đài Loan, Hồng Kông hoặc đại lục. Chỉ đổi từ có từ hai chữ trở lên. Tên riêng vẫn có thể đổi, chẳng hạn “三藩市” thành “舊金山”.'),
    'skipped; OpenCC keeps the characters': 'đã bỏ qua; chữ đơn vẫn do OpenCC quyết định',
    'Apply MediaWiki post-processing after OpenCC (Default: False)': (
        'Xử lý MediaWiki sau OpenCC (mặc định: tắt)'),
    'MediaWiki zhconv layer: {0}': 'Lớp MediaWiki zhconv: {0}',
    'MediaWiki zhconv layer unavailable; skipping': 'Không có lớp MediaWiki zhconv; đã bỏ qua',
    'MediaWiki zhconv: on': 'Xử lý MediaWiki: bật',
    'MediaWiki zhconv: off': 'Xử lý MediaWiki: tắt',
    'Quotation Marks': 'Đặt ký hiệu',
    'Advanced options': 'Tùy chọn nâng cao',
    'Output and fonts': 'Đầu ra và phông chữ',
    'Bilingual annotation section': 'Chú thích song ngữ',
    'Image text': 'Chữ trong ảnh',
    'Example': 'Ví dụ',
    'Click example to switch option': 'Bấm ví dụ để đổi tùy chọn',
    'Click example to toggle option': 'Bấm ví dụ để bật hoặc tắt tùy chọn này',
    'Text Direction:': 'Đặt hướng chữ:',
    'Horizontal': 'Trái sang phải (ngang)',
    'Vertical': 'Trên xuống dưới (dọc)',
    'Horizontal (short)': 'Ngang',
    'Vertical (short)': 'Dọc',
    'Keep original layout': 'Giữ nguyên bố cục gốc, không đổi ngang hay dọc',
    'Select the desired text orientation': 'Chọn thứ tự đọc từ trái sang phải hoặc từ trên xuống dưới',
    'Update punctuation': 'Cập nhật dấu câu',
    'Quotation marks help': 'Đổi kiểu dấu ngoặc cho khớp dạng tiếng Trung đích.',
    'Include metadata': 'Gồm siêu dữ liệu',
    'Include metadata help': 'Cũng chuyển tên sách, tác giả, thẻ, nhà xuất bản và phần Nhận xét.',
    'CJK font policy': 'Cách xử lý phông tiếng Trung',
    'CJK font policy keep': 'Giữ nguyên',
    'CJK font policy serif': 'Thống nhất kiểu Tống / serif',
    'CJK font policy sans': 'Thống nhất kiểu Hắc / sans',
    'Current fonts: {0}': 'Phông hiện tại: “{0}”',
    'No specific fonts detected; the reader’s default fonts will be used.': (
        'Không thấy phông riêng; trình đọc sẽ dùng phông mặc định.'),
    'CJK font policy serif help': 'Thống nhất phần thân về phông Tống / Minh (serif).',
    'CJK font policy sans help': 'Thống nhất phần thân về phông Hắc (sans-serif).',
    'CJK embedded simplified font warning': (
        'Sách này nhúng “{0}”, có thể thiếu glyph phồn thể. Nên chọn cách thống nhất phông.'),
    'CJK embedded font general warning': (
        'Sách này có phông nhúng; nếu giữ nguyên, sau khi chuyển có thể trông không đều.'),
    'Add identifying suffix to generated book title': 'Thêm hậu tố nhận diện vào tên sách mới',
    'Suffix timestamp format': 'Định dạng thời gian của hậu tố',
    'Suffix timestamp off': 'Tắt',
    'Suffix timestamp iso': 'Kiểu ISO (dễ sắp xếp)',
    'Suffix timestamp compact': 'Gọn',
    'Suffix timestamp no seconds': 'Không có giây',
    'Generated book suffix help': (
        'Thêm một dấu ngắn (dạng chữ, vùng, thời gian tùy chọn) vào cuối tên sách mới. Chọn Tắt để bỏ hậu tố nhận diện.'),
    'Use conversion date for new book': 'Đặt Ngày của sách mới bằng lúc chuyển',
    'Use conversion date for new book help': (
        'Ngày của sách mới là hôm nay, để bạn tìm bằng cách sắp xếp theo Ngày. Tắt: giữ Ngày của sách gốc.'),
    'Generated book suffix example': 'TênSách_{}_07-29_21-34',
    'Generated book suffix example off': 'TênSách',
    'Generated book suffix example iso': 'TênSách_{}_2026-08-06_14-23-09',
    'Generated book suffix example compact': 'TênSách_{}_20260806_142309',
    'Generated book suffix example no seconds': 'TênSách_{}_2026-08-06_14-23',
    'Store conversion info in Comments': 'Ghi thông tin chuyển vào Nhận xét',
    'Store conversion info in Comments help': 'Thêm một tóm tắt chuyển ngắn vào Nhận xét của sách mới.',
    'Comments script tags: {}': 'Hệ chữ: {}',
    'Comments image count: {}': 'Ảnh: {}',
    'Comments embedded fonts: {}': 'Phông nhúng: {}',
    'Comments embedded fonts none': 'không',
    'Comments ebook version: {}': 'Phiên bản định dạng: {}',
    'Create Chinese script column': 'Thêm dấu giản/phồn',
    'Chinese script column title': 'Dấu giản/phồn',
    'Chinese script column purpose': (
        'Thêm một cột dấu giản/phồn tùy chỉnh, giống thẻ sách, cách nhau bằng dấu phẩy. Cột hiện ra sau khi bạn khởi động lại calibre. Sách giản thể được đánh dấu 「简体中文」.'),
    'Chinese script column name': 'Giản/phồn',
    'Chinese script column description': (
        'Các dấu giản/phồn cách nhau bằng dấu phẩy, giống thẻ. Sách giản thể được đánh dấu 简体中文.'),
    'Chinese script mark no selection': 'Chọn một sách, rồi thêm dấu giản/phồn.',
    'Chinese script mark not one book': (
        'Mỗi lần chỉ thêm dấu cho một sách. Đang chọn {count} sách: {titles}.'),
    'Chinese script mark already': (
        '“{title}” đã có dấu giản/phồn: {marks}.'),
    'Chinese script mark added': 'Đã thêm dấu giản/phồn cho “{title}”: {marks}.',
    'Chinese script mark added restart': (
        'Đã thêm dấu giản/phồn cho “{title}”: {marks}. Khởi động lại calibre để thấy cột này trong thư viện.'),
    'Chinese script mark unknown script': (
        'Không phân biệt được “{title}” là giản thể hay phồn thể, nên không thêm dấu.'),
    'Chinese script mark no format': (
        '“{title}” không có EPUB hoặc AZW3, nên không thêm dấu giản/phồn.'),
    'Chinese script mark failed': 'Không thêm được dấu giản/phồn cho “{title}” ({marks}): {error}',
    'Chinese script mark not saved': 'dấu chưa được ghi',
    'Chinese script column exists': 'Thư viện này đã có cột hệ chữ.',
    'Chinese script column created': (
        'Đã tạo cột hệ chữ. Khởi động lại calibre, rồi chuyển lại để sách mới nhận dấu.'),
    'Chinese script column renamed': (
        'Đã đổi tiêu đề cột thành “{}”. Nếu danh sách sách vẫn hiện tên cũ, hãy khởi động lại calibre.'),
    'Chinese script column create failed: {}': 'Không tạo được cột hệ chữ: {}',
    'Chinese script column missing': (
        'Thư viện này chưa có cột giản/phồn. Hãy thêm dấu trong hộp thoại chuyển, rồi khởi động lại calibre.'),
    'Chinese script column no library': 'Hãy mở một thư viện calibre trước.',
    'Bilingual annotation': 'Chú thích song ngữ (hiện bản gốc bên dưới)',
    'Bilingual annotation help': 'Dòng chính là chữ đã chuyển, bên dưới là bản gốc cỡ nhỏ hơn.',
    'Bilingual original mode': 'Chế độ bản gốc song ngữ',
    'Bilingual mode keep full original': 'Giữ toàn bộ bản gốc',
    'Bilingual mode keep changed characters': 'Chỉ giữ chữ đã đổi',
    'Bilingual mode full help': 'Dòng thứ hai hiện toàn bộ bản gốc (liền mạch).',
    'Bilingual mode changed help': 'Dòng thứ hai chỉ giữ các chữ đã đổi (có khoảng trống).',
    'Bilingual original mode: {0}': 'Chế độ bản gốc song ngữ: {0}',
    'Bilingual original mode: full or changed (Default: full)': (
        'Chế độ bản gốc song ngữ: full (giữ bản gốc) hoặc changed (chỉ giữ chữ đã đổi). Mặc định: full'),
    'Forced conversion (coverage first)': 'Chuyển cưỡng bức (ưu tiên độ phủ)',
    'Forced conversion coverage help': (
        'Chuyển mạnh hơn khi giản thể và phồn thể lẫn nhau. Cần chú thích song ngữ. Ví dụ: 软體/软件 → 軟件'),
    'Forced pivot conversion: {0}': 'Chuyển cưỡng bức qua trục giản thể: {0}',
    'enabled': 'bật',
    'disabled': 'tắt',
    'Force coverage-first conversion through a Simplified pivot (requires --bilingual-annotation)': (
        'Bắt buộc chuyển ưu tiên độ phủ qua trục giản thể (cần --bilingual-annotation)'),
    '--force-pivot requires --direction s2t and --bilingual-annotation': (
        '--force-pivot cần --direction s2t và --bilingual-annotation'),
    'Lighter output': 'Đầu ra gọn hơn',
    'Remove embedded font files': 'Xóa tệp phông nhúng',
    'Remove embedded font files help': (
        'Bỏ phông đóng trong sách để tệp nhỏ hơn, nhanh hơn; trình đọc dùng phông hệ thống.'),
    'Remove image files from book': 'Xóa tệp ảnh khỏi sách',
    'Remove image files from book help': (
        'Bỏ minh họa và bìa, để lại sách gần như chỉ còn chữ và xử lý nhanh hơn.'),
    'Remove leading spaces': 'Xóa khoảng trắng đầu đoạn',
    'Remove leading spaces help': (
        'Bỏ khoảng trắng ở đầu đoạn, gồm hai khoảng trắng tiếng Trung thường dùng để thụt dòng.'),
    'Add paragraph gap': 'Thêm một khoảng nhỏ giữa các đoạn',
    'Add paragraph gap help': (
        'Sau khi bỏ khoảng trắng đầu đoạn, các đoạn có thể nằm sát nhau. Khi bật, khoảng cách hiện tại được kiểm tra. Nếu khoảng phía trên hoặc phía dưới đoạn đã lớn hơn 0 thì giữ nguyên, nên chuyển lại không cộng thêm một khoảng nữa. Chỉ khi chưa có khoảng mới thêm lề dưới nhỏ thông dụng 0.8em.'),
    'Vision OCR disabled because images removed': (
        'OCR cần ảnh, nên không dùng được khi “Xóa tệp ảnh” đang bật.'),
    'Progress stage lighter output': 'Đang xóa phông/ảnh…',
    'Enable Vision OCR image enhancement': 'Bật tăng cường ảnh bằng Vision OCR',
    'Vision OCR help': 'Nhận chữ Trung trong ảnh và đưa vào phép chuyển (chỉ trên hệ thống được hỗ trợ).',
    'Vision OCR unsupported': 'Nhận chữ trong ảnh chưa dùng được',
    'Vision OCR unsupported message': (
        'Đọc chữ Trung trong ảnh cần macOS 12 trở lên. Tính năng này đã tắt cho lần chuyển này.'),
    'Vision OCR language notice': 'Thông báo ngôn ngữ Vision OCR',
    'Vision OCR language notice summary': 'Ngôn ngữ OCR ưu tiên hiện không có trên thiết bị macOS này.',
    'OCR language missing problem': 'Thiếu ngôn ngữ OCR ưu tiên ({}) trên hệ thống này.',
    'OCR language missing suggestion': 'Nên tắt tăng cường Vision OCR cho lần chuyển này.',
    'OCR language missing action': (
        'Mở Cài đặt macOS > Cài đặt chung > Ngôn ngữ & Vùng, thêm hoặc tải gói ngôn ngữ cần thiết, rồi thử OCR lại.'),
    'Vision OCR large job notice': 'OCR nhiều ảnh',
    'Vision OCR large job summary': 'Đã thấy {} ảnh. OCR có thể mất nhiều thời gian. Bạn có muốn chạy OCR cho lần chuyển này không?',
    'Vision OCR large job details': 'Chọn “Bỏ qua OCR” sẽ giữ các cài đặt chuyển khác và chỉ tắt OCR cho lần chạy này.',
    'Run OCR': 'Chạy OCR',
    'Skip OCR': 'Bỏ qua OCR',
    'OCR notice problem line': 'Vấn đề: {}',
    'OCR notice suggestion line': 'Gợi ý: {}',
    'OCR notice action line': 'Việc cần làm: {}',
    'OCR disabled preview': 'OCR đang tắt; không có bản xem nhận dạng.',
    'OCR enabled but no preview': 'Vision OCR đã chạy nhưng không có mẫu chữ trong ảnh.',
    'OCR preview header': 'Mẫu OCR gần đây (3 mục mới nhất):',
    'OCR preview item': '[{}] Ảnh: {}',
    'OCR preview recognized': 'Đã nhận: {}',
    'OCR preview converted': 'Đã chuyển: {}',
    'No OCR sample text': 'Không có chữ mẫu',
    'OCR summary line': 'Đã chạy OCR: nhận {} ảnh, tạo {} kết quả chữ. Mẫu: {}',
    'OCR summary images line': 'Số ảnh: {}, tên (tối đa 3): {}',
    'OCR enabled but not used summary': 'OCR đang bật nhưng lần chuyển này không dùng (không thấy chữ trong ảnh phù hợp).',
    'OCR enabled but no image resources summary': 'OCR đang bật nhưng gói EPUB này không có tài nguyên ảnh.',
    'OCR enabled but no delta summary': 'OCR đã chạy, nhưng chữ nhận ra khớp mô tả ảnh hiện có nên không cần đổi tệp.',
    'OCR executed with no content delta; creating a new copy for review.': (
        'OCR đã chạy và nội dung không khác; vẫn tạo một bản mới để bạn xem lại.'),
    'Settings...': 'Cài đặt…',
    'Entire eBook': 'Cả sách điện tử',
    'Current File': 'Tệp hiện tại',
    'Tagged Text in Current File': 'Chữ đã đánh dấu trong tệp hiện tại',
    '“Tagged Text” is bracketed by <!--PI_SELTEXT_START--> and <!--PI_SELTEXT_END-->': (
        '“Chữ đã đánh dấu” được bao bởi <!--PI_SELTEXT_START--> và <!--PI_SELTEXT_END-->'),
    'Source': 'Đặt phạm vi chuyển',
    'Punctuation': 'Dấu câu',
    'Clear All': 'Bỏ chọn hết',
    'Set All': 'Chọn hết',
    'Default': 'Mặc định',
    'Valid input/output combinations:\nNot Applicable': 'Các cặp đầu vào/đầu ra hợp lệ:\nKhông áp dụng',
    'Valid input/output combinations:\nHong Kong/Mainland\nMainland/Mainland\nTaiwan/Mainland\nMainland/Japanese Kanji': (
        'Các cặp đầu vào/đầu ra hợp lệ:\nHồng Kông/Đại lục\nĐại lục/Đại lục\nĐài Loan/Đại lục\nĐại lục/Hán tự Nhật'),
    'Valid input/output combinations:\nMainland/Hong Kong\nMainland/Mainland\nMainland/Taiwan\nJapanese Kanji/Mainland': (
        'Các cặp đầu vào/đầu ra hợp lệ:\nĐại lục/Hồng Kông\nĐại lục/Đại lục\nĐại lục/Đài Loan\nHán tự Nhật/Đại lục'),
    'Valid input/output combinations:\nHong Kong/Mainland\nMainland/Hong Kong\nTaiwan/Mainland\nMainland/Taiwan\nMainland/Mainland\nHong Kong/Hong Kong\nTaiwan/Taiwan\nHong Kong/Taiwan\nTaiwan/Hong Kong': (
        'Các cặp đầu vào/đầu ra hợp lệ:\nHồng Kông/Đại lục\nĐại lục/Hồng Kông\nĐài Loan/Đại lục\nĐại lục/Đài Loan\nĐại lục/Đại lục\nHồng Kông/Hồng Kông\nĐài Loan/Đài Loan\nHồng Kông/Đài Loan\nĐài Loan/Hồng Kông'),
    'Target phrases not available for Hong Kong ↔ Taiwan conversion. Only character variants are adjusted; regional wording is not swapped.': (
        'Không dùng cụm từ vùng khi chuyển Hồng Kông ↔ Đài Loan. Chỉ chỉnh dạng chữ; không đổi cách nói theo vùng.'),
    'Convert Chinese Text Simplified/Traditional': 'Chuyển giản–phồn',
    'No book open': 'Chưa mở sách',
    'Need to have a book open first.': 'Hãy mở một sách trước, rồi mới chuyển.',
    'Before: Text Conversion': 'Trước: chuyển chữ',
    'No Changes': 'Không đổi',
    'The output configuration selected is not supported.\n Please use a different Input/Output Language Styles combination': (
        'Cặp ngôn ngữ này không chuyển được. Hãy chọn hướng chuyển khác.'),
    'Failed': 'Thất bại',
    'Failed to convert Chinese, click "Show details" for more info': (
        'Chuyển tiếng Trung thất bại, bấm “Hiện chi tiết” để xem thêm'),
    'No text meeting your criteria was found to change.\nNo changes made.': (
        'Không có nội dung nào cần đổi.'),
    'Cannot Process': 'Không xử lý được',
    'No file open for editing or the current file is not an (x)html file.': (
        'Hãy mở một tệp HTML trong trình soạn, rồi mới chuyển.'),
    'Converting': 'Đang chuyển',
    'OK': 'OK',
    'Start Processing': 'Bắt đầu xử lý',
    'Cancel': 'Hủy',
    'Processing…': 'Đang xử lý…',
    'Processing complete': 'Xử lý xong',
    'OCR progress': 'Tiến trình OCR',
    'Processing progress': 'Tiến trình xử lý',
    'OCR progress status': 'Tiến trình OCR: {}/{} ảnh',
    'Progress stage starting': 'Đang bắt đầu…',
    'Progress stage metadata': 'Đang cập nhật siêu dữ liệu…',
    'Progress stage orientation': 'Đang cập nhật hướng chữ…',
    'Progress stage html': 'Đang chuyển phần thân {}/{}',
    'Progress stage polish': 'Đang cập nhật kiểu…',
    'Progress stage complete': 'Bước chuyển của sách này đã xong',
    'OCR completed status': 'Đã OCR xong {} ảnh',
    'Result preview': 'Xem trước kết quả',
    'New books will be added to the library; original files are not modified.': (
        'Sách mới sẽ được thêm vào thư viện; tệp gốc không bị sửa.'),
    'Processing ({}/{}): {}': 'Đang xử lý ({}/{}): {}',
    'Current book progress label': '{}/{} “{}”',
    'Preparing background conversion…': 'Đang chuẩn bị chuyển nền…',
    'Background conversion is still running. You can reopen this window when processing completes.': (
        'Việc chuyển nền vẫn đang chạy. Cửa sổ này sẽ hiện lại khi xử lý xong.'),
    'Hide': 'Ẩn',
    'Library conversion is already running.': 'Thư viện đang được chuyển. Hãy đợi lần này xong rồi thử lại.',
    'No changes for “{}”; no new book created.': '“{}” không có thay đổi dùng được; không tạo sách mới.',
    'Source: {}\nNew book: {}\nLibrary id: {}\nFormat: {}\nSuffix: {}': (
        'Sách gốc: {}\nSách mới: {}\nMã thư viện: {}\nĐịnh dạng: {}\nHậu tố: {}'),
    'Source: {}\nNew book: {}\nLibrary id: {}\nFormat: {}': (
        'Sách gốc: {}\nSách mới: {}\nMã thư viện: {}\nĐịnh dạng: {}'),
    'Saved file log line': 'Đã lưu tệp: {}, đường dẫn: {}',
    'Saved file name: {}': 'Đã lưu tệp: {}',
    'Saved file path: {}': 'Đường dẫn lưu: {}',
    'Log conversion id: {}': 'Mã chuyển: {}',
    'Log generated at (local time): {}': 'Tạo lúc (giờ máy): {}',
    'Log suffix time hint': 'Cuối hậu tố là giờ-phút-giây (HH-MM-SS); đó không phải phiên bản plugin.',
    'Converted by Chinese Conversion · 简繁转换(for calibre) plugin': (
        'Chuyển bằng plugin “Chinese Conversion · 简繁转换 (for calibre)”'),
    'Plugin comments tagline': (
        'Hỗ trợ đổi bố cục ngang/dọc và chuyển qua lại giữa phồn thể và giản thể. Hoàn toàn ngoại tuyến — không dùng mô hình ngôn ngữ lớn.'),
    '----Log numbered marker----': '---- ({}/{}) {} ----',
    'Log phase header': '—— ({}/{}) {} ——',
    'Log phase prepare': 'Chuẩn bị',
    'Log phase processing': 'Đang chuyển',
    'Log phase summary': 'Tổng kết',
    'Log book heading: {}': '“{}”',
    'Log label result': 'Kết quả',
    'Log label time': 'Thời gian',
    'Log label chars': 'Chữ',
    'Log label replacements': 'Thay',
    'Log label steps': 'Bước',
    'Log label preview': 'Xem',
    'Log label diagnostics': 'Ghi chú',
    'Log label segmentation': 'Từ',
    'Log label file': 'Tệp',
    'Log label mark': 'Dấu',
    'Log book outcome created: {}': 'Sách mới “{}”',
    'Log book outcome unchanged': 'Bản gốc không đổi, không có sách mới',
    'Log book chars line: {} {}': '{:,} đã đọc · {:,} đã chuyển',
    'Log replacement summary: {} {}': '{:,} chỗ · {:,} cặp',
    'Log replacement omitted: {}': '… bỏ qua {} cặp nữa',
    'Log diagnostic omitted: {}': '… bỏ qua {} ghi chú nữa',
    'Log sum new': 'Mới',
    'Log sum unchanged': 'Giữ',
    'Log sum failed': 'Thất bại',
    'Log sum time': 'Thời gian',
    'Log sum read': 'Đã đọc',
    'Log sum converted': 'Đã chuyển',
    'Log sum about': 'Khoảng',
    'Log wan characters: {}': 'khoảng {} × 10.000 chữ',
    'Log raw characters: {}': '{:,} chữ',
    'Log under one minute': 'chưa đầy 1 phút',
    'Log elapsed labeled: {}': 'trong {}',
    'Log summary rhythm: {} {}': '{0}, {1}',
    'Log chip images: {}': 'đã xóa ảnh {}',
    'Log chip fonts: {}': 'phông nhúng {}',
    'Log chip leading spaces: {}': 'khoảng trắng đầu {}',
    'Log chip gap added': 'đã thêm khoảng đoạn',
    'Log chip gap kept': 'khoảng đoạn đã có sẵn',
    'Log chip bilingual': 'song ngữ',
    'Log chip quotation western': 'ngoặc kiểu Tây',
    'Log chip quotation east asian': 'ngoặc Đông Á',
    'Log chip horizontal': 'ngang',
    'Log chip vertical': 'dọc',
    'Log chip punctuation': 'dấu câu',
    'Log chip serif': 'serif',
    'Log chip sans': 'sans',
    'Log chip mediawiki': 'xử lý MediaWiki',
    'Log chip phrases': 'cụm từ',
    'Log chip metadata': 'thông tin sách',
    'Log chip jieba': 'tách từ',
    'Log chip ocr': 'chữ trong ảnh',
    'Log chip suffix: {}': 'hậu tố {}',
    'Log book result divider': 'Kết quả của “{}”',
    '----Log book info----': '---- Thông tin sách ----',
    '----Log applied steps----': '----Các bước đã làm----',
    'Log removed leading spaces: {}': 'Đã xóa khoảng trắng đầu ở {} chỗ trong văn bản.',
    'Log leading spaces none': 'Đã kiểm tra khoảng trắng đầu; không có chỗ cần xóa.',
    'Log paragraph gap added': 'Đã thêm khoảng 0.8em dưới các đoạn chưa có khoảng cách.',
    'Log paragraph gap kept': 'Đã kiểm tra khoảng cách đoạn. Khoảng hiện có đã lớn hơn 0, nên không thêm.',
    'Log removed embedded fonts: {}': 'Đã xóa {} tệp phông nhúng.',
    'Log embedded fonts none': 'Đã kiểm tra phông nhúng; không có gì để xóa.',
    'Log removed images: {}': 'Đã xóa {} ảnh khỏi sách.',
    'Log images none': 'Đã kiểm tra ảnh; không có gì để xóa.',
    'Log bilingual applied': 'Đã thêm dòng song ngữ (chữ đã chuyển, bản gốc ở dưới).',
    'Log quotation western': 'Đã đổi dấu ngoặc sang kiểu Tây.',
    'Log quotation east asian': 'Đã đổi dấu ngoặc sang kiểu Đông Á.',
    'Log orientation horizontal': 'Đã đặt hướng chữ thành ngang.',
    'Log orientation vertical': 'Đã đặt hướng chữ thành dọc.',
    'Log punctuation applied': 'Đã chỉnh dấu câu theo hướng chữ.',
    'Log cjk font serif': 'Đã thống nhất phông tiếng Trung về kiểu Tống / serif.',
    'Log cjk font sans': 'Đã thống nhất phông tiếng Trung về kiểu Hắc / sans.',
    'Log mediawiki applied': 'Sau OpenCC, đã thay các từ vùng Wikipedia dài từ hai chữ trở lên.',
    'Log target phrases applied': 'Đã dùng cụm từ vùng của miền đích.',
    'Log metadata applied': 'Đã chuyển thông tin sách (tên, tác giả và các trường tương tự).',
    'Log jieba applied': 'Đã tách từ trước khi chuyển.',
    'Log ocr applied': 'Đã đọc chữ Trung trong ảnh và đưa vào phép chuyển.',
    '----Log conversion stats----': '---- Thống kê chuyển ----',
    '----Log replacements----': '---- Thống kê thay thế ----',
    '----Log conversion diagnostics----': '---- Chẩn đoán chuyển ----',
    '----Log preview----': '---- Xem trước ----',
    '----Log Jieba samples----': '---- Mẫu tách từ ----',
    '----Log book info begin----': '----Bắt đầu thông tin xử lý sách----',
    '----Log book info end----': '----Kết thúc thông tin xử lý sách----',
    '----Log preview begin----': '----Bắt đầu kết quả xem trước----',
    '----Log preview end----': '----Kết thúc kết quả xem trước----',
    '----Log replacements begin----': '----Bắt đầu thống kê thay thế----',
    '----Log replacements end----': '----Kết thúc thống kê thay thế----',
    '----Log conversion stats begin----': '----Bắt đầu thống kê chuyển----',
    '----Log conversion stats end----': '----Kết thúc thống kê chuyển----',
    '----Log conversion diagnostics begin----': '----Bắt đầu chẩn đoán chuyển----',
    '----Log conversion diagnostics end----': '----Kết thúc chẩn đoán chuyển----',
    'Conversion diagnostics: {} suspicious hits': 'Hãy xem {} chỗ này:',
    'Conversion diagnostics': 'Hãy xem lại một phần chữ đã chuyển',
    'Conversion completed with suspicious text that may need review.': (
        'Chuyển xong. Một vài chữ nên xem lại một chút.'),
    '  Traditional-only input in Simplified mode: {}': '  Chữ phồn thể gặp khi chuyển sang giản thể: {}',
    '  Ambiguous character fallbacks: {}': '  Chữ có nhiều cách viết: {}',
    '  Mixed input: {} (context: {})': '  Chữ lẫn giản thể và phồn thể: {} (chữ gần đó: {})',
    '  Ambiguous fallback: {} → {}': '  Một chữ, nhiều dạng: {} → {}',
    '… and {} more samples not shown': '… còn {} mẫu chưa hiện',
    'Conversion stats total characters: {}': 'Tổng số chữ: {}',
    'Conversion stats converted characters: {}': 'Chữ đã chuyển: {}',
    'Conversion stats replacement hits: {}': 'Lần thay của OpenCC: {}',
    'Conversion stats process time: {}': 'Thời gian xử lý: {}',
    'Comments conversion info header': 'Thông tin chuyển',
    'Comments credit': 'Chuyển bởi 简繁转换',
    'Comments label direction': 'Hướng',
    'Comments label when': 'Lúc',
    'Comments label version': 'Phiên bản',
    'Comments conversion direction: {}': 'Hướng chuyển: {}',
    'Comments direction trad to simp: {} → {}': 'Phồn thể → giản thể ({} → {})',
    'Comments direction simp to trad: {} → {}': 'Giản thể → phồn thể ({} → {})',
    'Comments direction trad to trad: {} → {}': 'Phồn thể → phồn thể ({} → {})',
    'Progress elapsed': 'Đã chạy {}',
    'Progress eta': 'Còn khoảng {}',
    'Progress chars': 'Chữ {} / đã chuyển {}',
    'Batch conversion stats summary': 'Tổng lô — thời gian {}, chữ {}, đã chuyển {}',
    'OpenCC replacements: {} hits, {} unique pairs': 'Thay thế OpenCC: {} chỗ, {} cặp khác nhau',
    '… and {} more unique pairs not shown': '… còn {} cặp khác nhau chưa hiện',
    'No OpenCC replacements recorded for this book.': 'Sách này không ghi lần thay từ nào của OpenCC.',
    '----Log summary begin----': '----Bắt đầu tổng kết xử lý----',
    '----Log summary end----': '----Kết thúc tổng kết xử lý----',
    'Preview length limit: {} characters': 'Giới hạn xem trước: {} chữ',
    'Preview truncated hint': 'Chữ xem trước đã bị cắt ở giới hạn trên.',
    'Preview file header': 'Tệp: {} ({} chữ đầu)',
    'Preview file header full': 'Tệp: {}',
    'File: ': 'Tệp: ',
    'Changed files: ': 'Tệp đã đổi: ',
    'No text excerpt available.': 'Không có đoạn chữ để xem.',
    'Unknown': 'Không rõ',
    'No changes (originals kept):': 'Không đổi (giữ bản gốc):',
    'Failed:': 'Thất bại:',
    'Created 1 new book in the library:': 'Đã tạo 1 sách mới trong thư viện:',
    'Created {} new books in the library:': 'Đã tạo {} sách mới trong thư viện:',
    'Failed: {}': 'Thất bại: {}',
    'Conversion succeeded. The new book is already in your library. Open the library and check the most recently added book (sort by Date).': (
        'Chuyển thành công. Sách mới đã nằm trong thư viện. Mở thư viện và xem sách thêm gần nhất (sắp xếp theo Ngày).'),
    'Conversion succeeded. {} new books are already in your library. Open the library and check the most recently added entries (sort by Date).': (
        'Chuyển thành công. {} sách mới đã nằm trong thư viện. Mở thư viện và xem các mục thêm gần nhất (sắp xếp theo Ngày).'),
    'Changed Files': 'Tệp đã đổi',
    'See what changed': 'Xem phần đã đổi',
    'Close': 'Đóng',
    'Plugin version: ': 'Phiên bản plugin: ',
    'Configuration file: ': 'Tệp cấu hình: ',
    'Output direction: ': 'Hướng đầu ra: ',
    'No change': 'Không đổi',
    'No Change': 'Không đổi',
    'Traditional->Simplified': 'Phồn thể→giản thể',
    'Simplified->Traditional': 'Giản thể→phồn thể',
    'Traditional->Traditional': 'Phồn thể→phồn thể',
    'Input locale: ': 'Vùng đầu vào: ',
    'Output locale: ': 'Vùng đầu ra: ',
    'Use destination phrases: ': 'Dùng cụm từ đích: ',
    'Quotation Mark Style: ': 'Kiểu dấu ngoặc: ',
    'Western': 'Kiểu Tây',
    'East Asian': 'Đông Á',
    'Text direction: ': 'Hướng chữ: ',
    'Update punctuation to match text direction: ': 'Cập nhật dấu câu cho khớp hướng chữ: ',
    'Output directory: Overwrite existing file': 'Thư mục đầu ra: ghi đè tệp hiện có',
    'Output directory: Same directory as input file': 'Thư mục đầu ra: cùng thư mục với tệp đầu vào',
    'Output directory: ': 'Thư mục đầu ra: ',
    'Output file basename suffix: ': 'Hậu tố tên tệp đầu ra: ',
    ' File(s) will be converted:': ' tệp sẽ được chuyển:',
    'Convert Chinese characters between traditional/simplified types and/or change text style.\nGenerally run as: calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [options] ebook-filepath\nPlugin Version: ': (
        'Chuyển chữ Trung giữa phồn thể và giản thể, và/hoặc đổi kiểu chữ.\n'
        'Thường chạy: calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [tùy chọn] đường-dẫn-sách\n'
        'Phiên bản plugin: '),
    'Set to the ebook origin locale if known (Default: cn)': 'Đặt vùng gốc của sách nếu biết (mặc định: cn)',
    'Set to the ebook target locale (Default: cn)': 'Đặt vùng đích của sách (mặc định: cn)',
    'Set to the ebook conversion direction (Default: none)': 'Đặt hướng chuyển của sách (mặc định: none)',
    'Convert phrases to target locale versions (Default: False)': 'Đổi cụm từ sang cách nói của vùng đích (mặc định: False)',
    'Keep original text with converted forms as bilingual annotations (Default: False)': (
        'Hiện chữ đã chuyển, bản gốc ở dưới dạng chú thích song ngữ (mặc định: False)'),
    'Bilingual annotation: ': 'Chú thích song ngữ: ',
    'Set to Western or East Asian (Default: no_change)': 'Đặt kiểu Tây hoặc Đông Á (mặc định: no_change)',
    'Set to the ebook origin locale if known (Default: no_change)': 'Đặt hướng chữ (mặc định: no_change)',
    'Update punctuation to match direction change (Default: False)': 'Cập nhật dấu câu cho khớp hướng (mặc định: False)',
    'Print out details as the conversion progresses (Default: False)': 'In chi tiết khi đang chuyển (mặc định: False)',
    'Run conversion operations without saving results (Default: False)': 'Chạy chuyển nhưng không lưu kết quả (mặc định: False)',
    'Do not print anything, ignore warnings - this option overrides the -s option (Default: False)': (
        'Không in gì, bỏ qua cảnh báo — tùy chọn này ghi đè tùy chọn -s (mặc định: False)'),
    'Set to the ebook output file directory (Default: overwrite existing ebook file)': (
        'Đặt thư mục tệp đầu ra (mặc định: ghi đè tệp sách hiện có)'),
    'Append a suffix to the output file basename (Default: )': 'Thêm hậu tố vào tên tệp đầu ra (mặc định: trống)',
    'Force processing by ignoring warnings (e.g. allow overwriting files with no prompt)': (
        'Bỏ qua cảnh báo và xử lý tiếp (ví dụ cho phép ghi đè không hỏi)'),
    'Show the settings based on user cmdline options and exit (Default: False)': (
        'Hiện cài đặt theo tùy chọn dòng lệnh rồi thoát (mặc định: False)'),
    'One or more epub and/or azw3 ebook filepaths - UNIX style wildcards accepted': (
        'Một hoặc nhiều đường dẫn sách epub và/hoặc azw3 — chấp nhận ký tự đại diện kiểu UNIX'),
    'Output directory not found': 'Không thấy thư mục đầu ra',
    'Multiple output directory not found - only one allowed:': 'Thấy nhiều thư mục đầu ra — chỉ được một:',
    'Output directory not a directory': 'Đường dẫn đầu ra không phải thư mục',
    'Discarding - Not a file: ': 'Bỏ qua — không phải tệp: ',
    'Discarding - Does not end in \'.epub\' or \'.azw3\': ': 'Bỏ qua — không kết thúc bằng \'.epub\' hoặc \'.azw3\': ',
    'The input/output/direction combination selected is not supported.\n Please use a different input/output/direction combination': (
        'Tổ hợp đầu vào/đầu ra/hướng đã chọn không được hỗ trợ.\nHãy dùng một tổ hợp khác.'),
    'No hanzi conversion': 'Không chuyển Hán tự',
    'Using opencc-python conversion configuration file: ': 'Đang dùng tệp cấu hình chuyển opencc-python: ',
    'No output directory specified, original ebook file will be overwritten. Is this OK? [N] or Y: ': (
        'Chưa chỉ thư mục đầu ra, tệp sách gốc sẽ bị ghi đè. Đồng ý không? [N] hoặc Y: '),
    'Exiting without changes': 'Thoát, không thay đổi',
    'No ebook files specified!': 'Chưa chỉ tệp sách điện tử!',
    'Converting ebook: ': 'Đang chuyển sách: ',
    'Changed': 'Đã đổi',
    'Unchanged - No file written': 'Không đổi — chưa ghi tệp',
    '   Overwriting file with changes: ': '   Đang ghi đè tệp bằng các thay đổi: ',
    '   --- TEST MODE - No Changes Written': '   --- CHẾ ĐỘ THỬ — chưa ghi thay đổi',
    '   Saving file to: ': '   Đang lưu vào: ',
    'No library open': 'Chưa mở thư viện',
    'Open a calibre library first.': 'Hãy mở một thư viện calibre trước.',
    'No books selected': 'Chưa chọn sách',
    'Select one or more books in the library, then run Chinese Conversion.': (
        'Chọn một hoặc nhiều sách trong thư viện, rồi chạy chuyển giản–phồn.'),
    'No conversion options were selected.': 'Hãy chọn ít nhất một tùy chọn chuyển, rồi thử lại.',
    'Skipped (no EPUB/AZW3):': 'Đã bỏ qua (không có EPUB/AZW3):',
    'Conversion complete': 'Chuyển xong',
    'Converted text in one book:': 'Đã chuyển chữ trong một sách:',
    'Converted text in {} books:': 'Đã chuyển chữ trong {} sách:',
    'Failed to convert one or more books, click "Show details" for more info': (
        'Một hoặc nhiều sách chuyển thất bại, bấm “Hiện chi tiết” để xem thêm'),
    'Convert traditional/simplified Chinese in selected books': 'Chuyển chữ Trung giản/phồn trong các sách đã chọn',
    'None of the selected books have an EPUB or AZW3 format.': 'Không sách nào đã chọn có định dạng EPUB hoặc AZW3.',
    'About': 'Giới thiệu',
    "What's new": 'Điểm mới ↗',
    'Check for updates': 'Tính năng bản mới ↗',
    'Open release notes confirm': 'Thao tác này mở trang Nowtiny của plugin trong trình duyệt.',
    'Open in browser': 'Mở trong trình duyệt ↗',
    'About Chinese Conversion · 简繁转换': 'Giới thiệu Chinese Conversion · 简繁转换',
    'Version {}': 'Phiên bản {}',
    'Version: {}': 'Phiên bản: {}',
    'About latest update': 'Cập nhật mới nhất ({date}): {note}',
    'About whats new': (
        'Từ điển chuyển đổi đã được nâng cấp.'),
    'Plugin description': (
        'Cách chuyển giản–phồn ngoại tuyến, không có LLM. Thêm chế độ song ngữ hiện cả hai dạng chữ, xóa ảnh, khoảng trắng đầu đoạn và phông nhúng, cùng một chế độ chuyển mọi chữ. Mục tiêu là chuyển sách điện tử đơn giản, miễn phí và dễ dùng. EPUB hiện cho kết quả tốt nhất.'),
    'About MobileRead link': '<a href="{url}">Chủ đề phát hành trên MobileRead</a>',
    'About recent updates link': '<a href="{url}">Cập nhật gần đây</a>',
    'About last updated': 'Cập nhật lần cuối: {}',
    'About welcome first run': (
        'Bắt đầu nhanh:\n'
        '1. Thêm Chuyển giản–phồn vào thanh công cụ chính (Tùy chọn → Thanh công cụ & menu).\n'
        '2. Chọn một hoặc nhiều sách EPUB/AZW3 trong thư viện.\n'
        '3. Bấm nút, chọn tùy chọn, rồi Bắt đầu xử lý.\n'
        '4. Xong thì mở mục mới trong thư viện (sách gốc không đổi).'),
    'About offline highlight': (
        'Chuyển sách vẫn hoàn toàn ngoại tuyến với OpenCC. Chỉ cửa sổ văn bản ngắn ZhConvert tùy chọn mới gửi chữ người dùng nhập lên mạng.'),
    'About features': 'Tính năng chính',
    'About features list': (
        '• Phồn thể ↔ giản thể, cùng cách nói phồn thể theo vùng (đại lục / Hồng Kông / Đài Loan)\n'
        '• Chuyển phồn thể Hồng Kông ↔ Đài Loan; chế độ cụm từ Hồng Kông / Đài Loan khi được hỗ trợ\n'
        '• Dấu ngoặc, bố cục trái sang phải / trên xuống dưới, và dấu câu\n'
        '• Chuyển hàng loạt EPUB/AZW3 trong thư viện; thêm sách mới, bản gốc không đổi\n'
        '• Cửa sổ ZhConvert trực tuyến tùy chọn cho chữ ngắn nhập tay (không đọc sách)\n'
        '• Nhật ký chuyển thư viện hiện số chữ, thời gian xử lý và thống kê thay thế của OpenCC\n'
        '• Có thể lưu tóm tắt chuyển vào Nhận xét; từ điển OpenCC ver.1.4.3-dev; giao diện: English, giản thể, phồn thể (Đài Loan / Hồng Kông), 日本語, Tiếng Việt'),
    'About quick start': 'Bắt đầu nhanh',
    'About quick start steps': (
        '1. Trong calibre, thêm plugin này vào thanh công cụ chính (Tùy chọn → Thanh công cụ & menu).\n'
        '2. Chọn một hoặc nhiều sách (EPUB hoặc AZW3) trong thư viện.\n'
        '3. Bấm Chuyển giản–phồn, chọn tùy chọn, rồi Bắt đầu xử lý.\n'
        '4. Xong thì tìm bản mới trong thư viện (sách gốc không đổi).'),
    'About lineage': (
        'Phát triển từ plugin Chinese Text Conversion của Hopkins cho calibre.\n'
        'Nhánh cộng đồng này (mô-đun: chinese_text_conversion) chạy từ thanh công cụ thư viện; bản gốc dùng menu plugin trong trình sửa sách (mô-đun: chinese_text).\n'
        'https://github.com/Hopkins1/TradSimpChinese'),
    'About release': 'Phát hành',
    'About release body': (
        'Chủ đề phát hành:\n'
        'https://www.mobileread.com/forums/showthread.php?t=373788\n'
        'Trạng thái danh mục: chưa có trong danh mục plugin chính thức của calibre.'),
    'About maintainer': 'Người bảo trì',
    'About maintainer body': (
        'Sheldon (nhánh cộng đồng của Hopkins1).\n'
        'Cũng bảo trì Ask AI Plugin — https://www.mobileread.com/forums/showthread.php?p=4547202#post4547202'),
    'About maintenance goals': 'Mục tiêu bảo trì',
    'About maintenance goals list': (
        '• Dễ dùng hơn\n'
        '• Chuyển bằng cách thêm sách mới vào thư viện, không sửa bản gốc\n'
        '• Plugin trên thanh công cụ thư viện, thay cho lối vào khó tìm chỉ có trong trình sửa'),
    'Got it': 'Đã hiểu',
    'About recommendations heading': 'Plugin calibre của Nowtiny',
    'About recommendation Markdown title': 'Markdown (for calibre)',
    'About recommendation Markdown desc': 'Chuyển sách thành tệp chữ Markdown và xuất ra một thư mục.',
    'About recommendation Ask AI title': 'Ask AI Plugin (for calibre)',
    'About recommendation Ask AI desc': 'Hỏi AI khi đọc và quản lý sách điện tử.',
    'About recommendation Simple Goal title': 'Simple Goal (for calibre)',
    'About recommendation Simple Goal desc': 'Giữ một danh sách ngắn các sách đang đọc. Đánh dấu xong hoặc đồng bộ tiến độ, và xem tổng.',
    'About recommendation Booktoast title': 'Booktoast (for calibre)',
    'About recommendation Booktoast desc': 'Khi calibre mở, một đoạn tô sáng ngẫu nhiên từ lần đọc trước sẽ hiện ra.',
    'About recommendation Ebbinghaus title': 'Ebbinghaus (for calibre)',
    'About recommendation Ebbinghaus desc': 'Ghi nhớ câu đã tô sáng theo đường cong quên lãng Ebbinghaus.',
    'About recommendation No Updates title': 'No Update (for calibre)',
    'About recommendation No Updates desc': 'Tắt nhắc phiên bản mới của calibre bằng một lần bấm. Thông báo cập nhật plugin vẫn bật.',
    'About recommendation Pagelook title': 'Pagelook (for calibre)',
    'About recommendation Pagelook desc': 'Đặt chiều cao dòng ngay lập tức. Đặt bố cục đọc của trình xem calibre theo cách của Apple Books.',
    'About also from Nowtiny': 'Công cụ khác của Nowtiny',
    'About recommendation iOS title': 'Trad&Simp Chinese Conversion (iOS)',
    'About recommendation iOS desc': 'Ứng dụng sách điện tử ngoại tuyến cho chữ Trung phồn thể và giản thể, có đối chiếu song ngữ',
    'About recommendation LoveLetter title': 'LoveLetter (iOS)',
    'About recommendation LoveLetter desc': 'Viết thư cho một người bạn qua thư AI',
    'About recommendation Sticker Cal title': 'Sticker Cal (iOS)',
    'About recommendation Sticker Cal desc': 'Lịch dán nhãn. Ảnh tự thành nhãn dán',
    'About recommendation Sillycard title': 'Sillycard on Phone (iOS)',
    'About recommendation Sillycard desc': 'Ứng dụng sắp xếp và sửa thẻ nhân vật Silly Tavern',
    'About recommendation Churchill Cards title': 'Churchill Cards (iOS)',
    'About recommendation Churchill Cards desc': 'Trò chơi bài trên iPhone theo kiểu Churchill Solitaire',
    'About recommendation What is this called title': 'What is this called? (iOS)',
    'About recommendation What is this called desc': 'Công cụ ghi lại trò đoán từ',
    'About recommendation BreakTodo title': 'BreakTodo (iOS)',
    'About recommendation BreakTodo desc': 'Thêm chi tiết cho một việc bằng cách gửi tin nhắn. Chỉ hỏi AI khi cần lời khuyên.',
    'About MobileRead note': 'Ghi chú: mỗi nút plugin mở trang Nowtiny tương ứng.',
    'About recommendations site link': 'Xem thêm trên <a href="{url}">Nowtiny</a>',
    'Please confirm the current book language is Chinese or Japanese Kanji.': (
        'Hãy xác nhận ngôn ngữ sách hiện tại là tiếng Trung hoặc Hán tự Nhật.'),
    'Language check': 'Kiểm tra ngôn ngữ',
    'Continue': 'Tiếp tục',
    'Book: {}\nLanguage: {}\nYou can still continue if this book contains Chinese or Japanese Kanji text.': (
        'Sách: {}\nNgôn ngữ: {}\nBạn vẫn có thể tiếp tục nếu sách này có chữ Trung hoặc Hán tự Nhật.'),
    'The following {} book(s) are not marked as Chinese or Japanese:': (
        '{} sách sau không được đánh dấu là tiếng Trung hoặc tiếng Nhật:'),
    'The following {} book(s) are not marked as Chinese or Japanese and will be skipped:': (
        '{} sách sau không được đánh dấu là tiếng Trung hoặc tiếng Nhật và sẽ bị bỏ qua:'),
    'Some selected books are not marked as Chinese or Japanese.': (
        'Một số sách đã chọn không được đánh dấu là tiếng Trung hoặc tiếng Nhật.'),
    'Skip listed books': 'Bỏ qua các sách trong danh sách',
    'Skipped (language not Chinese/Japanese):': 'Đã bỏ qua (ngôn ngữ không phải Trung/Nhật):',
    'All selected books were skipped by language check.': (
        'Không chuyển sách nào đã chọn, vì ngôn ngữ không phải tiếng Trung hay tiếng Nhật.'),
}
