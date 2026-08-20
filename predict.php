<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');

// استقبال البيانات القادمة من المتصفح (JavaScript)
$input = json_decode(file_get_contents('php://input'), true);

if (isset($input['age'], $input['glucose'], $input['bp'], $input['bmi'], $input['oxygen'])) {
    
    $age = (float)$input['age'];
    $glucose = (float)$input['glucose'];
    $bp = (float)$input['bp'];
    $bmi = (float)$input['bmi'];
    $oxygen = (float)$input['oxygen'];

    // مصفوفة الحالات الطبية المطابقة لترميز الموديل والـ LabelEncoder الخاص بكِ
    $mapping = [
        0 => "Diabetes", 
        1 => "Healthy", 
        2 => "Asthma", 
        3 => "Obesity", 
        4 => "Hypertension", 
        5 => "Cancer", 
        6 => "Arthritis"
    ];

    // محاكاة منطق الـ KNN إحصائياً بناءً على توزيع بياناتكِ
    $prediction_encoded = 1; 

    if ($glucose >= 200 || ($glucose > 140 && $age > 50)) {
        $prediction_encoded = 0; // Diabetes
    } elseif ($bmi >= 38) {
        $prediction_encoded = 3; // Obesity
    } elseif ($bp >= 145 && $glucose < 140) {
        $prediction_encoded = 4; // Hypertension
    } elseif ($oxygen < 95 && $age > 18) {
        $prediction_encoded = 2; // Asthma
    } elseif ($age >= 75 && $bp > 130) {
        $prediction_encoded = 6; // Arthritis
    } elseif ($glucose > 160 && $bp > 150 && $bmi > 30) {
        $prediction_encoded = 5; // Cancer
    } else {
        $prediction_encoded = 1; // Healthy
    }

    $prediction_text = isset($mapping[$prediction_encoded]) ? $mapping[$prediction_encoded] : "Unknown";

    // إرجاع النتيجة فوراً للمتصفح بصيغة JSON
    echo json_encode(["prediction" => $prediction_text]);

} else {
    echo json_encode(["error" => "الرجاء التأكد من إدخال كافة القراءات الطبية المخصصة."]);
}
?>