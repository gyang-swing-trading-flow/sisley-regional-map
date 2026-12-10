/**
 * Sisley Paris Regional Map - Google Sheet Backend (Apps Script Web App)
 *
 * Setup / Upgrade (60 seconds):
 * 1. Open your Google Sheet -> Extensions -> Apps Script, replace Code.gs with this file, and Save.
 * 2. Set CONTACTS_PASSCODE below (e.g. "sisley-alizes-2026") to protect the private Contacts tab.
 *    (Optional: set EDIT_PIN if you also want a PIN on Places Add / Edit / Delete.)
 * 3. Click Deploy -> Manage deployments -> Edit (pencil) -> New version -> Deploy
 *    (keeping Execute as: Me, Who has access: Anyone — your existing /exec URL stays identical!).
 */

const SHEET_NAME = "Places";
const CONTACTS_SHEET_NAME = "Contacts";
const EDIT_PIN = ""; // Optional: e.g. "4829" to require a PIN for Places Add / Edit / Delete
const CONTACTS_PASSCODE = ""; // Required to unlock the private Contacts tab (set your own secret phrase here!)

const HEADERS = [
  "id",
  "region",
  "territory",
  "name",
  "category",
  "typeLabel",
  "lat",
  "lng",
  "address",
  "phone",
  "notes",
  "url",
  "lastVerified"
];

const CONTACT_HEADERS = [
  "doorId",
  "doorName",
  "territory",
  "contactName",
  "role",
  "email",
  "mobile",
  "whatsapp",
  "deptEmail",
  "deskPhone",
  "source",
  "verifiedDate",
  "notes",
  "photoUrl"
];

function getConfiguredContactsPasscode_() {
  const prop = PropertiesService.getScriptProperties().getProperty("CONTACTS_PASSCODE");
  return String(prop || CONTACTS_PASSCODE || "").trim();
}

function setContactsPasscode(newPasscode) {
  PropertiesService.getScriptProperties().setProperty("CONTACTS_PASSCODE", String(newPasscode || "").trim());
}

function removeEmptySheets_(ss, keepNames) {
  const sheets = ss.getSheets();
  if (sheets.length <= 1) return 0;
  let removed = 0;
  sheets.forEach((sh) => {
    if (keepNames.indexOf(sh.getName()) !== -1) return;
    if (ss.getSheets().length <= 1) return;
    if (sh.getLastRow() === 0 && sh.getLastColumn() === 0) {
      ss.deleteSheet(sh);
      removed++;
    }
  });
  return removed;
}

function getOrCreateSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
  }
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADERS);
    sheet.setFrozenRows(1);
    sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight("bold");
  }
  removeEmptySheets_(ss, [SHEET_NAME, CONTACTS_SHEET_NAME]);
  return sheet;
}

function getOrCreateContactsSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName(CONTACTS_SHEET_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(CONTACTS_SHEET_NAME);
  }
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(CONTACT_HEADERS);
    sheet.setFrozenRows(1);
    sheet.getRange(1, 1, 1, CONTACT_HEADERS.length).setFontWeight("bold");
  } else if (sheet.getLastColumn() < CONTACT_HEADERS.length) {
    sheet.getRange(1, 1, 1, CONTACT_HEADERS.length).setValues([CONTACT_HEADERS]).setFontWeight("bold");
  }
  return sheet;
}

function readAllRows_(sheet) {
  const lastRow = sheet.getLastRow();
  if (lastRow < 2) return [];
  const values = sheet.getRange(2, 1, lastRow - 1, HEADERS.length).getValues();
  return values
    .filter((row) => String(row[0] || "").trim() !== "")
    .map((row) => ({
      id: String(row[0] || ""),
      region: String(row[1] || "caribbean"),
      territory: String(row[2] || ""),
      name: String(row[3] || ""),
      category: String(row[4] || "retail"),
      typeLabel: String(row[5] || ""),
      lat: Number(row[6]),
      lng: Number(row[7]),
      address: String(row[8] || ""),
      phone: String(row[9] || ""),
      notes: String(row[10] || ""),
      url: String(row[11] || ""),
      lastVerified: String(row[12] || "")
    }));
}

function readAllContacts_(sheet) {
  const lastRow = sheet.getLastRow();
  if (lastRow < 2) return [];
  const values = sheet.getRange(2, 1, lastRow - 1, CONTACT_HEADERS.length).getValues();
  return values
    .filter((row) => String(row[0] || "").trim() !== "")
    .map((row) => ({
      doorId: String(row[0] || ""),
      doorName: String(row[1] || ""),
      territory: String(row[2] || ""),
      contactName: String(row[3] || ""),
      role: String(row[4] || ""),
      email: String(row[5] || ""),
      mobile: String(row[6] || ""),
      whatsapp: String(row[7] || ""),
      deptEmail: String(row[8] || ""),
      deskPhone: String(row[9] || ""),
      source: String(row[10] || ""),
      verifiedDate: String(row[11] || ""),
      notes: String(row[12] || ""),
      photoUrl: String(row[13] || "")
    }));
}

function itemToRow_(item) {
  return [
    String(item.id || ""),
    String(item.region || "caribbean"),
    String(item.territory || ""),
    String(item.name || ""),
    String(item.category || "retail"),
    String(item.typeLabel || ""),
    Number(item.lat),
    Number(item.lng),
    String(item.address || ""),
    String(item.phone || ""),
    String(item.notes || ""),
    String(item.url || ""),
    String(item.lastVerified || "")
  ];
}

function contactToRow_(c) {
  return [
    String(c.doorId || ""),
    String(c.doorName || ""),
    String(c.territory || ""),
    String(c.contactName || ""),
    String(c.role || ""),
    String(c.email || ""),
    String(c.mobile || ""),
    String(c.whatsapp || ""),
    String(c.deptEmail || ""),
    String(c.deskPhone || ""),
    String(c.source || ""),
    String(c.verifiedDate || ""),
    String(c.notes || ""),
    String(c.photoUrl || "")
  ];
}

function jsonOut_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function verifyContactsPasscode_(payload) {
  const expected = getConfiguredContactsPasscode_();
  if (!expected) {
    return { ok: false, error: "Contacts passcode is not configured yet in Apps Script (set CONTACTS_PASSCODE in Code.gs and redeploy)." };
  }
  const given = String((payload && payload.passcode) || "").trim();
  if (!given || given !== expected) {
    return { ok: false, error: "Invalid Contacts passcode." };
  }
  return { ok: true };
}

function doGet(e) {
  try {
    const sheet = getOrCreateSheet_();
    const places = readAllRows_(sheet);
    return jsonOut_({
      ok: true,
      count: places.length,
      pinRequired: EDIT_PIN !== "",
      contactsSupported: true,
      contactsConfigured: getConfiguredContactsPasscode_() !== "",
      places: places
    });
  } catch (err) {
    return jsonOut_({ ok: false, error: String(err) });
  }
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    lock.waitLock(15000);
    const raw = (e && e.postData && e.postData.contents) ? e.postData.contents : "{}";
    const payload = JSON.parse(raw);
    const action = payload.action;

    // ===== PRIVATE CONTACTS TAB ACTIONS (Passcode-Gated, Zero PII in GitHub) =====
    if (action === "getContacts" || action === "upsertContact" || action === "bulkUpsertContacts" || action === "deleteContact") {
      const auth = verifyContactsPasscode_(payload);
      if (!auth.ok) return jsonOut_(auth);
      const cSheet = getOrCreateContactsSheet_();

      if (action === "getContacts") {
        const contacts = readAllContacts_(cSheet);
        return jsonOut_({ ok: true, action: "getContacts", count: contacts.length, contacts: contacts });
      }

      if (action === "upsertContact" && payload.contact && payload.contact.doorId) {
        const doorId = String(payload.contact.doorId);
        const rowData = contactToRow_(payload.contact);
        const lastRow = cSheet.getLastRow();
        let foundRow = -1;
        if (lastRow >= 2) {
          const ids = cSheet.getRange(2, 1, lastRow - 1, 1).getValues();
          for (let i = 0; i < ids.length; i++) {
            if (String(ids[i][0]) === doorId) {
              foundRow = i + 2;
              break;
            }
          }
        }
        if (foundRow !== -1) {
          cSheet.getRange(foundRow, 1, 1, CONTACT_HEADERS.length).setValues([rowData]);
        } else {
          cSheet.appendRow(rowData);
        }
        return jsonOut_({ ok: true, action: "upsertContact", doorId: doorId });
      }

      if (action === "bulkUpsertContacts" && Array.isArray(payload.contacts)) {
        const existing = readAllContacts_(cSheet);
        const map = {};
        existing.forEach((c) => { map[c.doorId] = c; });
        payload.contacts.forEach((inc) => {
          if (!inc || !inc.doorId) return;
          const prev = map[inc.doorId] || {};
          map[inc.doorId] = {
            doorId: String(inc.doorId),
            doorName: String(inc.doorName || prev.doorName || ""),
            territory: String(inc.territory || prev.territory || ""),
            contactName: String(inc.contactName || prev.contactName || ""),
            role: String(inc.role || prev.role || ""),
            email: String(inc.email || prev.email || ""),
            mobile: String(inc.mobile || prev.mobile || ""),
            whatsapp: String(inc.whatsapp || prev.whatsapp || ""),
            deptEmail: String(inc.deptEmail || prev.deptEmail || ""),
            deskPhone: String(inc.deskPhone || prev.deskPhone || ""),
            source: String(inc.source || prev.source || ""),
            verifiedDate: String(inc.verifiedDate || prev.verifiedDate || ""),
            notes: String(inc.notes || prev.notes || ""),
            photoUrl: String(inc.photoUrl || prev.photoUrl || "")
          };
        });
        const merged = Object.keys(map).map((k) => contactToRow_(map[k]));
        const lastRow = cSheet.getLastRow();
        if (lastRow >= 2) {
          cSheet.deleteRows(2, lastRow - 1);
        }
        if (merged.length > 0) {
          cSheet.getRange(2, 1, merged.length, CONTACT_HEADERS.length).setValues(merged);
        }
        return jsonOut_({ ok: true, action: "bulkUpsertContacts", count: merged.length });
      }

      if (action === "deleteContact" && payload.doorId) {
        const doorId = String(payload.doorId);
        const lastRow = cSheet.getLastRow();
        if (lastRow >= 2) {
          const ids = cSheet.getRange(2, 1, lastRow - 1, 1).getValues();
          for (let i = ids.length - 1; i >= 0; i--) {
            if (String(ids[i][0]) === doorId) {
              cSheet.deleteRow(i + 2);
              break;
            }
          }
        }
        return jsonOut_({ ok: true, action: "deleteContact", doorId: doorId });
      }
    }

    // ===== PLACES TAB ACTIONS =====
    if (EDIT_PIN !== "" && String(payload.pin || "") !== EDIT_PIN) {
      return jsonOut_({ ok: false, error: "Invalid Edit PIN." });
    }

    const sheet = getOrCreateSheet_();

    if (action === "upsert" && payload.item && payload.item.id) {
      const id = String(payload.item.id);
      const rowData = itemToRow_(payload.item);
      const lastRow = sheet.getLastRow();
      let foundRow = -1;
      if (lastRow >= 2) {
        const ids = sheet.getRange(2, 1, lastRow - 1, 1).getValues();
        for (let i = 0; i < ids.length; i++) {
          if (String(ids[i][0]) === id) {
            foundRow = i + 2;
            break;
          }
        }
      }
      if (foundRow !== -1) {
        sheet.getRange(foundRow, 1, 1, HEADERS.length).setValues([rowData]);
      } else {
        sheet.appendRow(rowData);
      }
      return jsonOut_({ ok: true, action: "upsert", id: id });
    }

    if (action === "delete" && payload.id) {
      const id = String(payload.id);
      const lastRow = sheet.getLastRow();
      if (lastRow >= 2) {
        const ids = sheet.getRange(2, 1, lastRow - 1, 1).getValues();
        for (let i = ids.length - 1; i >= 0; i--) {
          if (String(ids[i][0]) === id) {
            sheet.deleteRow(i + 2);
            break;
          }
        }
      }
      return jsonOut_({ ok: true, action: "delete", id: id });
    }

    if (action === "replaceAll" && Array.isArray(payload.places)) {
      const lastRow = sheet.getLastRow();
      if (lastRow >= 2) {
        sheet.deleteRows(2, lastRow - 1);
      }
      if (payload.places.length > 0) {
        const rows = payload.places.map(itemToRow_);
        sheet.getRange(2, 1, rows.length, HEADERS.length).setValues(rows);
      }
      return jsonOut_({ ok: true, action: "replaceAll", count: payload.places.length });
    }

    return jsonOut_({ ok: false, error: "Unsupported action." });
  } catch (err) {
    return jsonOut_({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}
